import express from 'express';
import cors from 'cors';
import dotenv from 'dotenv';
import crypto from 'node:crypto';
import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { defaultUserId, pool, query } from './db.js';

dotenv.config();

const app = express();
const port = Number(process.env.PORT || 8118);
const host = process.env.HOST || '127.0.0.1';
const __dirname = path.dirname(fileURLToPath(import.meta.url));
const uploadDir = path.resolve(__dirname, '..', 'uploads');
const publicApiBase = process.env.PUBLIC_API_BASE || '/dui/api';

app.use(cors({ origin: true, credentials: true }));
app.use('/api/uploads', express.static(uploadDir));
app.use(express.json({ limit: '8mb' }));

function ok(res, data = {}, meta = {}) {
  res.json({ ok: true, data, ...meta });
}

function asyncRoute(handler) {
  return (req, res, next) => Promise.resolve(handler(req, res, next)).catch(next);
}

function hashPassword(password) {
  const salt = crypto.randomBytes(16).toString('hex');
  const hash = crypto.pbkdf2Sync(String(password), salt, 120000, 32, 'sha256').toString('hex');
  return `pbkdf2_sha256$120000$${salt}$${hash}`;
}

function verifyPassword(password, stored) {
  if (!stored) return false;
  const [scheme, iterations, salt, expected] = String(stored).split('$');
  if (scheme !== 'pbkdf2_sha256' || !iterations || !salt || !expected) return false;
  const actual = crypto.pbkdf2Sync(String(password), salt, Number(iterations), 32, 'sha256').toString('hex');
  return crypto.timingSafeEqual(Buffer.from(actual, 'hex'), Buffer.from(expected, 'hex'));
}

function tokenHash(token) {
  return crypto.createHash('sha256').update(token).digest('hex');
}

function sanitizePhone(phone) {
  return String(phone || '').replace(/\D/g, '');
}

async function createSession(userId) {
  const token = crypto.randomBytes(32).toString('base64url');
  const expiresAt = new Date(Date.now() + 1000 * 60 * 60 * 24 * 30);
  await query(
    'INSERT INTO auth_sessions (user_id, token_hash, expires_at) VALUES (?, ?, ?)',
    [userId, tokenHash(token), expiresAt]
  );
  return { token, expiresAt };
}

async function loadUser(userId) {
  const rows = await query(
    `SELECT u.id, u.nickname, u.phone, u.avatar_url AS avatarUrl, u.role, u.status,
            u.member_level_id AS memberLevelId, l.code AS levelCode, l.name AS levelName,
            l.min_points AS levelMinPoints, l.benefits AS levelBenefits
     FROM users u
     LEFT JOIN member_levels l ON l.id = u.member_level_id
     WHERE u.id = ?
     LIMIT 1`,
    [userId]
  );
  return rows[0] || null;
}

async function requireAuth(req, roles = []) {
  const header = req.get('authorization') || '';
  const token = header.replace(/^Bearer\s+/i, '').trim();
  if (!token) {
    const error = new Error('AUTH_REQUIRED');
    error.status = 401;
    throw error;
  }
  const rows = await query(
    `SELECT s.user_id AS userId
     FROM auth_sessions s
     JOIN users u ON u.id = s.user_id
     WHERE s.token_hash = ? AND s.expires_at > NOW() AND u.status = 'active'
     LIMIT 1`,
    [tokenHash(token)]
  );
  if (!rows[0]) {
    const error = new Error('SESSION_EXPIRED');
    error.status = 401;
    throw error;
  }
  const user = await loadUser(rows[0].userId);
  if (roles.length && !roles.includes(user.role)) {
    const error = new Error('FORBIDDEN');
    error.status = 403;
    throw error;
  }
  await query('UPDATE auth_sessions SET last_seen_at = CURRENT_TIMESTAMP WHERE token_hash = ?', [tokenHash(token)]);
  return user;
}

function authPayload(user, session) {
  return {
    token: session.token,
    expiresAt: session.expiresAt,
    user
  };
}

function jsonArray(value) {
  if (!value) return [];
  if (Array.isArray(value)) return value;
  try {
    const parsed = JSON.parse(value);
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

async function createMessage(userId, title, content, type = 'notice') {
  await query(
    'INSERT INTO messages (user_id, title, content, type) VALUES (?, ?, ?, ?)',
    [userId, title, content, type]
  );
}

function normalizeReviewAction(action) {
  const value = String(action || '').trim();
  if (['approved', 'rejected', 'supplement'].includes(value)) return value;
  const error = new Error('INVALID_REVIEW_ACTION');
  error.status = 400;
  throw error;
}

function cleanTeamPayload(body = {}) {
  const name = String(body.name || '').trim();
  const slogan = String(body.slogan || '').trim();
  const bonusPool = Math.max(0, Number(body.bonusPool || body.bonus_pool || 0));
  const monthlyProductLimit = Math.max(1, Number(body.monthlyProductLimit || body.monthly_product_limit || 10));
  const memberCount = Math.max(0, Number(body.memberCount || body.member_count || 0));
  const activeCount = Math.max(0, Number(body.activeCount || body.active_count || 0));
  const ranking = Math.max(0, Number(body.ranking || 0));
  const isPinned = body.isPinned === true || body.is_pinned === true || Number(body.isPinned || body.is_pinned || 0) === 1 ? 1 : 0;
  const leaderUserId = body.leaderUserId || body.leader_user_id ? Number(body.leaderUserId || body.leader_user_id) : null;
  return { name, slogan, bonusPool, monthlyProductLimit, memberCount, activeCount, ranking, isPinned, leaderUserId };
}

async function ensureUploadTables() {
  await query(`
    CREATE TABLE IF NOT EXISTS app_settings (
      setting_key VARCHAR(80) PRIMARY KEY,
      setting_value VARCHAR(500) NOT NULL,
      updated_by BIGINT DEFAULT NULL,
      updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
  `);
  await query(`
    CREATE TABLE IF NOT EXISTS uploaded_files (
      id BIGINT PRIMARY KEY AUTO_INCREMENT,
      user_id BIGINT NOT NULL,
      original_name VARCHAR(255) DEFAULT NULL,
      stored_name VARCHAR(255) NOT NULL,
      mime_type VARCHAR(120) DEFAULT NULL,
      file_size BIGINT NOT NULL DEFAULT 0,
      public_url VARCHAR(500) NOT NULL,
      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
      INDEX idx_uploaded_files_user (user_id)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
  `);
  await query(
    `INSERT INTO app_settings (setting_key, setting_value)
     VALUES ('image_compression_quality', '50')
     ON DUPLICATE KEY UPDATE setting_value = setting_value`,
  );
}

function clampImageQuality(value) {
  const quality = Math.round(Number(value || 50));
  return Math.min(100, Math.max(1, Number.isFinite(quality) ? quality : 50));
}

function readMultipartFile(req) {
  return new Promise((resolve, reject) => {
    const contentType = req.get('content-type') || '';
    const match = contentType.match(/boundary=([^;]+)/i);
    if (!match) {
      const error = new Error('MULTIPART_BOUNDARY_REQUIRED');
      error.status = 400;
      reject(error);
      return;
    }
    const boundary = `--${match[1]}`;
    const chunks = [];
    let total = 0;
    req.on('data', (chunk) => {
      total += chunk.length;
      if (total > 10 * 1024 * 1024) {
        req.destroy(new Error('FILE_TOO_LARGE'));
        return;
      }
      chunks.push(chunk);
    });
    req.on('error', reject);
    req.on('end', () => {
      const body = Buffer.concat(chunks);
      const text = body.toString('latin1');
      let cursor = 0;
      while (cursor >= 0) {
        const partStart = text.indexOf(boundary, cursor);
        if (partStart < 0) break;
        const headerEnd = text.indexOf('\r\n\r\n', partStart);
        if (headerEnd < 0) break;
        const headers = text.slice(partStart + boundary.length, headerEnd);
        const disposition = headers.match(/content-disposition:[^\r\n]*filename="([^"]*)"/i);
        const dataStart = headerEnd + 4;
        const nextBoundary = text.indexOf(`\r\n${boundary}`, dataStart);
        if (nextBoundary < 0) break;

        if (disposition) {
          const mime = headers.match(/content-type:\s*([^\r\n]+)/i)?.[1]?.trim() || 'application/octet-stream';
          resolve({
            originalName: Buffer.from(disposition[1], 'latin1').toString('utf8'),
            mime,
            buffer: body.subarray(dataStart, nextBoundary)
          });
          return;
        }
        cursor = nextBoundary + 2;
      }

      const error = new Error('FILE_REQUIRED');
      error.status = 400;
      reject(error);
    });
  });
}

async function assignTeamLeader(conn, teamId, leaderUserId) {
  if (!leaderUserId) {
    await conn.execute('UPDATE teams SET leader_user_id = NULL WHERE id = ?', [teamId]);
    await conn.execute("UPDATE team_members SET role = 'member', pinned = 0 WHERE team_id = ? AND role = 'leader'", [teamId]);
    return null;
  }

  const [[user]] = await conn.execute(
    'SELECT id, nickname, phone, status FROM users WHERE id = ? LIMIT 1',
    [leaderUserId]
  );
  if (!user) {
    const error = new Error('LEADER_NOT_FOUND');
    error.status = 400;
    throw error;
  }
  if (user.status !== 'active') {
    const error = new Error('LEADER_NOT_ACTIVE');
    error.status = 400;
    throw error;
  }

  const [[captainLevel]] = await conn.execute('SELECT id FROM member_levels WHERE code = ? LIMIT 1', ['captain']);
  await conn.execute(
    'UPDATE users SET role = ?, member_level_id = COALESCE(?, member_level_id) WHERE id = ?',
    ['captain', captainLevel?.id || null, leaderUserId]
  );
  await conn.execute("UPDATE team_members SET role = 'member', pinned = 0 WHERE team_id = ? AND user_id <> ? AND role = 'leader'", [teamId, leaderUserId]);
  await conn.execute(
    `INSERT INTO team_members (user_id, team_id, role, contribution, ranking, active_products, pinned)
     VALUES (?, ?, 'leader', 0, 0, 0, 1)
     ON DUPLICATE KEY UPDATE role = 'leader', pinned = 1, updated_at = CURRENT_TIMESTAMP`,
    [leaderUserId, teamId]
  );
  await conn.execute('UPDATE teams SET leader_user_id = ? WHERE id = ?', [leaderUserId, teamId]);
  return user;
}

app.get('/api/health', asyncRoute(async (_req, res) => {
  await query('SELECT 1 AS ok');
  ok(res, {
    service: 'kanzhong-dui-api',
    database: process.env.DB_NAME,
    time: new Date().toISOString()
  });
}));

app.get('/api/upload/config', asyncRoute(async (_req, res) => {
  await ensureUploadTables();
  const rows = await query('SELECT setting_value AS value FROM app_settings WHERE setting_key = ? LIMIT 1', ['image_compression_quality']);
  ok(res, { imageCompressionQuality: clampImageQuality(rows[0]?.value || 50) });
}));

app.patch('/api/upload/config', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['captain', 'admin']);
  await ensureUploadTables();
  const imageCompressionQuality = clampImageQuality(req.body.imageCompressionQuality);
  await query(
    `INSERT INTO app_settings (setting_key, setting_value, updated_by)
     VALUES ('image_compression_quality', ?, ?)
     ON DUPLICATE KEY UPDATE setting_value = VALUES(setting_value), updated_by = VALUES(updated_by)`,
    [String(imageCompressionQuality), user.id]
  );
  ok(res, { imageCompressionQuality });
}));

app.post('/api/uploads/images', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  await ensureUploadTables();
  const file = await readMultipartFile(req);
  if (!file.mime.startsWith('image/')) {
    return res.status(400).json({ ok: false, error: 'IMAGE_ONLY' });
  }
  const extByMime = {
    'image/jpeg': '.jpg',
    'image/jpg': '.jpg',
    'image/png': '.png',
    'image/webp': '.webp',
    'image/gif': '.gif'
  };
  const originalExt = path.extname(file.originalName || '').toLowerCase();
  const ext = extByMime[file.mime] || (['.jpg', '.jpeg', '.png', '.webp', '.gif'].includes(originalExt) ? originalExt : '.jpg');
  const storedName = `${Date.now()}-${crypto.randomBytes(8).toString('hex')}${ext}`;
  await fs.mkdir(uploadDir, { recursive: true });
  const target = path.join(uploadDir, storedName);
  await fs.writeFile(target, file.buffer);
  const publicUrl = `${publicApiBase}/uploads/${storedName}`;
  await query(
    `INSERT INTO uploaded_files (user_id, original_name, stored_name, mime_type, file_size, public_url)
     VALUES (?, ?, ?, ?, ?, ?)`,
    [user.id, file.originalName || '', storedName, file.mime, file.buffer.length, publicUrl]
  );
  ok(res, {
    url: publicUrl,
    originalName: file.originalName,
    mimeType: file.mime,
    size: file.buffer.length
  });
}));

app.get('/api/member-levels', asyncRoute(async (_req, res) => {
  const rows = await query(
    'SELECT id, code, name, min_points AS minPoints, benefits, sort_order AS sortOrder FROM member_levels ORDER BY sort_order ASC, id ASC'
  );
  ok(res, rows);
}));

app.post('/api/auth/register', asyncRoute(async (req, res) => {
  const phone = sanitizePhone(req.body.phone);
  const password = String(req.body.password || '');
  const nickname = String(req.body.nickname || '').trim() || `看中会员${phone.slice(-4)}`;
  const inviteCode = String(req.body.inviteCode || '').trim().toUpperCase();

  if (!/^1\d{10}$/.test(phone)) return res.status(400).json({ ok: false, error: 'PHONE_INVALID' });
  if (password.length < 6) return res.status(400).json({ ok: false, error: 'PASSWORD_TOO_SHORT' });
  if (!inviteCode) return res.status(400).json({ ok: false, error: 'INVITE_CODE_REQUIRED' });

  const inviteRows = await query(
    `SELECT * FROM invite_codes
     WHERE code = ? AND status = 'active'
       AND used_count < max_uses
       AND (expires_at IS NULL OR expires_at > NOW())
     LIMIT 1`,
    [inviteCode]
  );
  const invite = inviteRows[0];
  if (!invite) return res.status(400).json({ ok: false, error: 'INVITE_CODE_INVALID' });

  const exists = await query('SELECT id FROM users WHERE phone = ? LIMIT 1', [phone]);
  if (exists[0]) return res.status(409).json({ ok: false, error: 'PHONE_EXISTS' });

  const result = await query(
    `INSERT INTO users (nickname, phone, password_hash, role, member_level_id, status)
     VALUES (?, ?, ?, ?, ?, 'active')`,
    [nickname, phone, hashPassword(password), invite.role || 'member', invite.member_level_id || null]
  );
  const userId = result.insertId;

  if (invite.team_id) {
    const memberRole = invite.role === 'captain' ? 'leader' : 'member';
    await query(
      `INSERT INTO team_members (user_id, team_id, role, contribution, ranking, active_products, pinned)
       VALUES (?, ?, ?, 0, 0, 0, 0)
       ON DUPLICATE KEY UPDATE role = VALUES(role), updated_at = CURRENT_TIMESTAMP`,
      [userId, invite.team_id, memberRole]
    );
  }

  await query('UPDATE invite_codes SET used_count = used_count + 1 WHERE id = ?', [invite.id]);
  const user = await loadUser(userId);
  const session = await createSession(userId);
  ok(res, authPayload(user, session));
}));

app.post('/api/auth/login', asyncRoute(async (req, res) => {
  const phone = sanitizePhone(req.body.phone);
  const password = String(req.body.password || '');
  if (!/^1\d{10}$/.test(phone) || !password) {
    return res.status(400).json({ ok: false, error: 'LOGIN_FIELDS_REQUIRED' });
  }

  const rows = await query(
    'SELECT id, password_hash AS passwordHash, status FROM users WHERE phone = ? LIMIT 1',
    [phone]
  );
  const account = rows[0];
  if (!account || account.status !== 'active' || !verifyPassword(password, account.passwordHash)) {
    return res.status(401).json({ ok: false, error: 'PHONE_OR_PASSWORD_WRONG' });
  }

  await query('UPDATE users SET last_login_at = CURRENT_TIMESTAMP WHERE id = ?', [account.id]);
  const user = await loadUser(account.id);
  const session = await createSession(account.id);
  ok(res, authPayload(user, session));
}));

app.post('/api/auth/login-or-register', asyncRoute(async (req, res) => {
  const phone = sanitizePhone(req.body.phone);
  const password = String(req.body.password || '');
  const nickname = String(req.body.nickname || '').trim() || `看中会员${phone.slice(-4)}`;
  const inviteCode = String(req.body.inviteCode || '').trim().toUpperCase();

  if (!/^1\d{10}$/.test(phone)) return res.status(400).json({ ok: false, error: 'PHONE_INVALID' });
  if (password.length < 6) return res.status(400).json({ ok: false, error: 'PASSWORD_TOO_SHORT' });

  const rows = await query(
    'SELECT id, password_hash AS passwordHash, status FROM users WHERE phone = ? LIMIT 1',
    [phone]
  );
  const account = rows[0];

  if (account) {
    if (account.status !== 'active' || !verifyPassword(password, account.passwordHash)) {
      return res.status(401).json({ ok: false, error: 'PHONE_OR_PASSWORD_WRONG' });
    }
    await query('UPDATE users SET last_login_at = CURRENT_TIMESTAMP WHERE id = ?', [account.id]);
    const user = await loadUser(account.id);
    const session = await createSession(account.id);
    return ok(res, authPayload(user, session), { mode: 'login' });
  }

  if (!inviteCode) return res.status(400).json({ ok: false, error: 'INVITE_CODE_REQUIRED' });

  const inviteRows = await query(
    `SELECT * FROM invite_codes
     WHERE code = ? AND status = 'active'
       AND used_count < max_uses
       AND (expires_at IS NULL OR expires_at > NOW())
     LIMIT 1`,
    [inviteCode]
  );
  const invite = inviteRows[0];
  if (!invite) return res.status(400).json({ ok: false, error: 'INVITE_CODE_INVALID' });

  const result = await query(
    `INSERT INTO users (nickname, phone, password_hash, role, member_level_id, status)
     VALUES (?, ?, ?, ?, ?, 'active')`,
    [nickname, phone, hashPassword(password), invite.role || 'member', invite.member_level_id || null]
  );
  const userId = result.insertId;

  if (invite.team_id) {
    const memberRole = invite.role === 'captain' ? 'leader' : 'member';
    await query(
      `INSERT INTO team_members (user_id, team_id, role, contribution, ranking, active_products, pinned)
       VALUES (?, ?, ?, 0, 0, 0, 0)
       ON DUPLICATE KEY UPDATE role = VALUES(role), updated_at = CURRENT_TIMESTAMP`,
      [userId, invite.team_id, memberRole]
    );
  }

  await query('UPDATE invite_codes SET used_count = used_count + 1 WHERE id = ?', [invite.id]);
  const user = await loadUser(userId);
  const session = await createSession(userId);
  ok(res, authPayload(user, session), { mode: 'register' });
}));

app.get('/api/auth/me', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  ok(res, user);
}));

app.get('/api/auth/me/summary', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  const [teams, certificates, claims] = await Promise.all([
    query(`
      SELECT t.id, t.name, t.slogan, t.leader_user_id AS leaderUserId, t.bonus_pool AS bonusPool,
             t.monthly_product_limit AS monthlyProductLimit,
             (SELECT COUNT(*) FROM team_members all_tm WHERE all_tm.team_id = t.id) AS memberCount,
             t.active_count AS activeCount, t.ranking, tm.role, tm.contribution,
             tm.active_products AS activeProducts, tm.pinned, 1 AS joined
      FROM team_members tm
      JOIN teams t ON t.id = tm.team_id
      WHERE tm.user_id = ?
      ORDER BY tm.pinned DESC, tm.contribution DESC, t.bonus_pool DESC, t.id ASC
    `, [user.id]),
    query(`SELECT c.id, c.title, c.description, c.progress, c.required_count AS requiredCount,
                  c.status, c.issued_at AS issuedAt, t.name AS teamName
           FROM certificates c
           LEFT JOIN teams t ON t.id = c.team_id
           WHERE c.user_id = ?
           ORDER BY c.id ASC`, [user.id]),
    query(`
      SELECT c.id, c.status, c.created_at AS createdAt, s.id AS souvenirId, s.team_id AS teamId,
             s.name, s.image_url AS imageUrl, s.quota_total AS quotaTotal, s.quota_left AS quotaLeft,
             s.description
      FROM souvenir_claims c
      JOIN souvenirs s ON s.id = c.souvenir_id
      WHERE c.user_id = ?
      ORDER BY c.created_at DESC, c.id DESC
    `, [user.id])
  ]);
  ok(res, { user, teams, certificates, claims });
}));

app.post('/api/auth/logout', asyncRoute(async (req, res) => {
  const header = req.get('authorization') || '';
  const token = header.replace(/^Bearer\s+/i, '').trim();
  if (token) await query('DELETE FROM auth_sessions WHERE token_hash = ?', [tokenHash(token)]);
  ok(res, { loggedOut: true });
}));

app.get('/api/admin/invite-codes', asyncRoute(async (req, res) => {
  await requireAuth(req, ['admin']);
  const rows = await query(
    `SELECT c.id, c.code, c.role, c.member_level_id AS memberLevelId, l.name AS levelName,
            c.team_id AS teamId, t.name AS teamName, c.max_uses AS maxUses, c.used_count AS usedCount,
            c.status, c.expires_at AS expiresAt, c.note, c.created_at AS createdAt
     FROM invite_codes c
     LEFT JOIN member_levels l ON l.id = c.member_level_id
     LEFT JOIN teams t ON t.id = c.team_id
     ORDER BY c.created_at DESC, c.id DESC`
  );
  ok(res, rows);
}));

app.post('/api/admin/invite-codes', asyncRoute(async (req, res) => {
  const admin = await requireAuth(req, ['admin']);
  const role = ['admin', 'captain', 'member'].includes(req.body.role) ? req.body.role : 'member';
  const code = String(req.body.code || crypto.randomBytes(5).toString('hex')).trim().toUpperCase();
  const levelRows = await query('SELECT id FROM member_levels WHERE code = ? LIMIT 1', [req.body.levelCode || (role === 'admin' ? 'admin' : role === 'captain' ? 'captain' : 'bronze')]);
  const levelId = req.body.memberLevelId || levelRows[0]?.id || null;
  const maxUses = Math.max(1, Number(req.body.maxUses || 1));
  const teamId = req.body.teamId || null;
  const note = String(req.body.note || '').trim();

  const result = await query(
    `INSERT INTO invite_codes (code, role, member_level_id, team_id, max_uses, status, created_by, note)
     VALUES (?, ?, ?, ?, ?, 'active', ?, ?)`,
    [code, role, levelId, teamId, maxUses, admin.id, note]
  );
  ok(res, { id: result.insertId, code, role, memberLevelId: levelId, maxUses });
}));

app.get('/api/admin/teams', asyncRoute(async (req, res) => {
  await requireAuth(req, ['admin']);
  const keyword = String(req.query.keyword || '').trim();
  const where = [];
  const params = [];
  if (keyword) {
    where.push('(t.name LIKE ? OR t.slogan LIKE ? OR u.nickname LIKE ? OR u.phone LIKE ?)');
    params.push(`%${keyword}%`, `%${keyword}%`, `%${keyword}%`, `%${keyword}%`);
  }
  const rows = await query(
    `SELECT t.id, t.name, t.slogan, t.leader_user_id AS leaderUserId,
            u.nickname AS leaderNickname, u.phone AS leaderPhone,
            t.bonus_pool AS bonusPool, t.monthly_product_limit AS monthlyProductLimit,
            COUNT(tm.user_id) AS memberCount, t.active_count AS activeCount, t.ranking,
            t.is_pinned AS isPinned, COUNT(tm.user_id) AS realMemberCount,
            t.created_at AS createdAt, t.updated_at AS updatedAt
     FROM teams t
     LEFT JOIN users u ON u.id = t.leader_user_id
     LEFT JOIN team_members tm ON tm.team_id = t.id
     ${where.length ? `WHERE ${where.join(' AND ')}` : ''}
     GROUP BY t.id, u.id
     ORDER BY t.is_pinned DESC, t.bonus_pool DESC, t.id ASC
     LIMIT 200`,
    params
  );
  ok(res, rows);
}));

app.post('/api/admin/teams', asyncRoute(async (req, res) => {
  await requireAuth(req, ['admin']);
  const payload = cleanTeamPayload(req.body);
  if (!payload.name) return res.status(400).json({ ok: false, error: 'TEAM_NAME_REQUIRED' });

  const conn = await pool.getConnection();
  try {
    await conn.beginTransaction();
    const [result] = await conn.execute(
      `INSERT INTO teams (name, slogan, bonus_pool, monthly_product_limit, member_count, active_count, ranking, is_pinned)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
      [
        payload.name,
        payload.slogan || null,
        payload.bonusPool,
        payload.monthlyProductLimit,
        payload.memberCount,
        payload.activeCount,
        payload.ranking,
        payload.isPinned
      ]
    );
    const teamId = result.insertId;
    if (payload.leaderUserId) await assignTeamLeader(conn, teamId, payload.leaderUserId);
    await conn.commit();
    ok(res, { id: teamId, ...payload, leaderUserId: payload.leaderUserId || null });
  } catch (error) {
    await conn.rollback();
    throw error;
  } finally {
    conn.release();
  }
}));

app.patch('/api/admin/teams/:id', asyncRoute(async (req, res) => {
  await requireAuth(req, ['admin']);
  const teamId = Number(req.params.id);
  const payload = cleanTeamPayload(req.body);
  if (!payload.name) return res.status(400).json({ ok: false, error: 'TEAM_NAME_REQUIRED' });

  const conn = await pool.getConnection();
  try {
    await conn.beginTransaction();
    const [result] = await conn.execute(
      `UPDATE teams
       SET name = ?, slogan = ?, bonus_pool = ?, monthly_product_limit = ?,
           member_count = ?, active_count = ?, ranking = ?, is_pinned = ?
       WHERE id = ?`,
      [
        payload.name,
        payload.slogan || null,
        payload.bonusPool,
        payload.monthlyProductLimit,
        payload.memberCount,
        payload.activeCount,
        payload.ranking,
        payload.isPinned,
        teamId
      ]
    );
    if (result.affectedRows === 0) {
      const error = new Error('TEAM_NOT_FOUND');
      error.status = 404;
      throw error;
    }
    if ('leaderUserId' in req.body || 'leader_user_id' in req.body) {
      await assignTeamLeader(conn, teamId, payload.leaderUserId);
    }
    await conn.commit();
    ok(res, { id: teamId, ...payload });
  } catch (error) {
    await conn.rollback();
    throw error;
  } finally {
    conn.release();
  }
}));

app.patch('/api/admin/teams/:id/leader', asyncRoute(async (req, res) => {
  await requireAuth(req, ['admin']);
  const teamId = Number(req.params.id);
  const leaderUserId = req.body.leaderUserId || req.body.leader_user_id ? Number(req.body.leaderUserId || req.body.leader_user_id) : null;

  const conn = await pool.getConnection();
  try {
    await conn.beginTransaction();
    const [[team]] = await conn.execute('SELECT id FROM teams WHERE id = ? LIMIT 1', [teamId]);
    if (!team) {
      const error = new Error('TEAM_NOT_FOUND');
      error.status = 404;
      throw error;
    }
    const leader = await assignTeamLeader(conn, teamId, leaderUserId);
    await conn.commit();
    ok(res, { teamId, leaderUserId: leader?.id || null });
  } catch (error) {
    await conn.rollback();
    throw error;
  } finally {
    conn.release();
  }
}));

app.delete('/api/admin/teams/:id', asyncRoute(async (req, res) => {
  await requireAuth(req, ['admin']);
  const teamId = Number(req.params.id);
  if (!Number.isFinite(teamId) || teamId <= 0) {
    return res.status(400).json({ ok: false, error: 'TEAM_ID_INVALID' });
  }

  const result = await query('DELETE FROM teams WHERE id = ?', [teamId]);
  if (result.affectedRows === 0) {
    return res.status(404).json({ ok: false, error: 'TEAM_NOT_FOUND' });
  }
  ok(res, { deleted: true, teamId });
}));

app.get('/api/admin/users', asyncRoute(async (req, res) => {
  await requireAuth(req, ['admin']);
  const role = String(req.query.role || '').trim();
  const levelCode = String(req.query.levelCode || '').trim();
  const keyword = String(req.query.keyword || '').trim();
  const where = [];
  const params = [];
  if (role) {
    where.push('u.role = ?');
    params.push(role);
  }
  if (levelCode) {
    where.push('l.code = ?');
    params.push(levelCode);
  }
  if (keyword) {
    where.push('(u.nickname LIKE ? OR u.phone LIKE ?)');
    params.push(`%${keyword}%`, `%${keyword}%`);
  }
  const rows = await query(
    `SELECT u.id, u.nickname, u.phone, u.avatar_url AS avatarUrl, u.role, u.status,
            u.member_level_id AS memberLevelId, l.code AS levelCode, l.name AS levelName,
            COALESCE(SUM(tm.contribution), 0) AS totalContribution,
            COUNT(tm.team_id) AS teamCount,
            u.last_login_at AS lastLoginAt, u.created_at AS createdAt
     FROM users u
     LEFT JOIN member_levels l ON l.id = u.member_level_id
     LEFT JOIN team_members tm ON tm.user_id = u.id
     ${where.length ? `WHERE ${where.join(' AND ')}` : ''}
     GROUP BY u.id, l.id
     ORDER BY FIELD(u.role, 'admin', 'captain', 'member'), totalContribution DESC, u.id ASC
     LIMIT 200`,
    params
  );
  ok(res, rows);
}));

app.patch('/api/admin/users/:id/classification', asyncRoute(async (req, res) => {
  await requireAuth(req, ['admin']);
  const userId = Number(req.params.id);
  const role = String(req.body.role || '').trim();
  const levelCode = String(req.body.levelCode || '').trim();
  const status = String(req.body.status || 'active').trim();
  if (!['admin', 'captain', 'member'].includes(role)) {
    return res.status(400).json({ ok: false, error: 'ROLE_INVALID' });
  }
  if (!['active', 'disabled'].includes(status)) {
    return res.status(400).json({ ok: false, error: 'STATUS_INVALID' });
  }
  const levels = await query('SELECT id FROM member_levels WHERE code = ? LIMIT 1', [levelCode]);
  if (!levels[0]) return res.status(400).json({ ok: false, error: 'LEVEL_INVALID' });

  await query(
    'UPDATE users SET role = ?, member_level_id = ?, status = ? WHERE id = ?',
    [role, levels[0].id, status, userId]
  );
  ok(res, await loadUser(userId));
}));

app.get('/api/me', asyncRoute(async (_req, res) => {
  ok(res, await loadUser(defaultUserId));
}));

app.get('/api/bootstrap', asyncRoute(async (_req, res) => {
  const [userRows, teams, products, souvenirs, certificates] = await Promise.all([
    query(`SELECT u.id, u.nickname, u.avatar_url AS avatarUrl, u.role, u.member_level_id AS memberLevelId,
                  l.code AS levelCode, l.name AS levelName
           FROM users u
           LEFT JOIN member_levels l ON l.id = u.member_level_id
           WHERE u.id = ? LIMIT 1`, [defaultUserId]),
    query(`
      SELECT t.id, t.name, t.slogan, t.bonus_pool AS bonusPool, t.monthly_product_limit AS monthlyProductLimit,
             (SELECT COUNT(*) FROM team_members all_tm WHERE all_tm.team_id = t.id) AS memberCount,
             t.active_count AS activeCount, t.ranking,
             tm.role, tm.contribution, tm.active_products AS activeProducts, tm.pinned
      FROM teams t
      LEFT JOIN team_members tm ON tm.team_id = t.id AND tm.user_id = ?
      ORDER BY tm.pinned DESC, t.bonus_pool DESC, t.id ASC
    `, [defaultUserId]),
    query('SELECT id, name, subtitle, image_url AS imageUrl, status, bonus_pool AS bonusPool, participants, want_count AS wantCount, feedback_count AS feedbackCount FROM products ORDER BY id ASC'),
    query('SELECT id, team_id AS teamId, name, image_url AS imageUrl, quota_total AS quotaTotal, quota_left AS quotaLeft, description FROM souvenirs ORDER BY id ASC'),
    query(`SELECT c.id, c.title, c.description, c.progress, c.required_count AS requiredCount,
                  c.status, c.issued_at AS issuedAt, t.name AS teamName
           FROM certificates c
           LEFT JOIN teams t ON t.id = c.team_id
           WHERE c.user_id = ?
           ORDER BY c.id ASC`, [defaultUserId])
  ]);

  ok(res, {
    user: userRows[0] || null,
    teams,
    products,
    souvenirs,
    certificates
  });
}));

app.get('/api/teams', asyncRoute(async (req, res) => {
  const userId = Number(req.query.userId || defaultUserId);
  const rows = await query(`
      SELECT t.id, t.name, t.slogan, t.leader_user_id AS leaderUserId, t.bonus_pool AS bonusPool,
           t.monthly_product_limit AS monthlyProductLimit,
           (SELECT COUNT(*) FROM team_members all_tm WHERE all_tm.team_id = t.id) AS memberCount,
           t.active_count AS activeCount, t.ranking, tm.role, tm.contribution,
           tm.active_products AS activeProducts, tm.pinned,
           CASE WHEN tm.user_id IS NULL THEN 0 ELSE 1 END AS joined
    FROM teams t
    LEFT JOIN team_members tm ON tm.team_id = t.id AND tm.user_id = ?
    ORDER BY joined DESC, tm.pinned DESC, t.bonus_pool DESC, t.id ASC
  `, [userId]);
  ok(res, rows);
}));

app.get('/api/teams/:id', asyncRoute(async (req, res) => {
  const rows = await query('SELECT * FROM teams WHERE id = ? LIMIT 1', [req.params.id]);
  if (!rows[0]) return res.status(404).json({ ok: false, error: 'TEAM_NOT_FOUND' });
  ok(res, rows[0]);
}));

app.post('/api/teams/:id/join', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  const userId = user.id;
  const teamId = Number(req.params.id);
  const teams = await query('SELECT id FROM teams WHERE id = ? LIMIT 1', [teamId]);
  if (!teams[0]) return res.status(404).json({ ok: false, error: 'TEAM_NOT_FOUND' });
  const result = await query(
    `INSERT INTO team_members (user_id, team_id, role, contribution, ranking, active_products, pinned)
     VALUES (?, ?, 'member', 0, 0, 0, 0)
     ON DUPLICATE KEY UPDATE updated_at = CURRENT_TIMESTAMP`,
    [userId, teamId]
  );
  if (result.affectedRows === 1) {
    await query(
      'UPDATE teams SET member_count = (SELECT COUNT(*) FROM team_members WHERE team_id = ?) WHERE id = ?',
      [teamId, teamId]
    );
  }
  ok(res, { joined: true, teamId, userId });
}));

app.delete('/api/teams/:id/join', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  const userId = user.id;
  const teamId = Number(req.params.id);
  const result = await query('DELETE FROM team_members WHERE user_id = ? AND team_id = ? AND role <> "leader"', [userId, teamId]);
  if (result.affectedRows > 0) {
    await query(
      'UPDATE teams SET member_count = (SELECT COUNT(*) FROM team_members WHERE team_id = ?) WHERE id = ?',
      [teamId, teamId]
    );
  }
  ok(res, { joined: false, teamId, userId });
}));

app.get('/api/products', asyncRoute(async (req, res) => {
  const userId = Number(req.query.userId || defaultUserId);
  const rows = await query(`
    SELECT p.id, p.name, p.subtitle, p.image_url AS imageUrl, p.status, p.bonus_pool AS bonusPool,
           p.participants, p.want_count AS wantCount, p.feedback_count AS feedbackCount,
           p.current_team_id AS currentTeamId,
           MAX(CASE WHEN pp.intent = 'join' THEN 1 ELSE 0 END) AS joined,
           MAX(CASE WHEN pp.intent = 'want' THEN 1 ELSE 0 END) AS wanted
    FROM products p
    LEFT JOIN product_participants pp ON pp.product_id = p.id AND pp.user_id = ?
    GROUP BY p.id
    ORDER BY p.id ASC
  `, [userId]);
  ok(res, rows);
}));

app.get('/api/products/:id', asyncRoute(async (req, res) => {
  const rows = await query(
    `SELECT id, name, subtitle, image_url AS imageUrl, status, bonus_pool AS bonusPool,
            participants, want_count AS wantCount, feedback_count AS feedbackCount,
            current_team_id AS currentTeamId
     FROM products
     WHERE id = ?
     LIMIT 1`,
    [req.params.id]
  );
  if (!rows[0]) return res.status(404).json({ ok: false, error: 'PRODUCT_NOT_FOUND' });
  ok(res, rows[0]);
}));

app.post('/api/products/:id/join', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  const productId = Number(req.params.id);
  const intent = String(req.body.intent || 'join') === 'want' ? 'want' : 'join';
  const products = await query('SELECT id FROM products WHERE id = ? LIMIT 1', [productId]);
  if (!products[0]) return res.status(404).json({ ok: false, error: 'PRODUCT_NOT_FOUND' });
  const result = await query(
    `INSERT INTO product_participants (user_id, product_id, intent)
     VALUES (?, ?, ?)
     ON DUPLICATE KEY UPDATE updated_at = CURRENT_TIMESTAMP`,
    [user.id, productId, intent]
  );
  if (result.affectedRows === 1) {
    const column = intent === 'want' ? 'want_count' : 'participants';
    await query(`UPDATE products SET ${column} = ${column} + 1 WHERE id = ?`, [productId]);
  }
  ok(res, { productId, intent });
}));

app.post('/api/product-feedback', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  const productId = Number(req.body.productId);
  if (!productId) return res.status(400).json({ ok: false, error: 'PRODUCT_REQUIRED' });
  const result = await query(
    `INSERT INTO product_feedback
       (user_id, product_id, duration, likes, dislikes, image_urls, proof_urls, status)
     VALUES (?, ?, ?, ?, ?, CAST(? AS JSON), CAST(? AS JSON), 'submitted')`,
    [
      user.id,
      productId,
      req.body.duration || '',
      req.body.likes || '',
      req.body.dislikes || '',
      JSON.stringify(req.body.imageUrls || []),
      JSON.stringify(req.body.proofUrls || [])
    ]
  );
  await query('UPDATE products SET feedback_count = feedback_count + 1 WHERE id = ?', [productId]);
  await createMessage(user.id, '反馈已提交', '你的真实反馈已提交给队长审核。', 'feedback');
  const rows = await query('SELECT * FROM product_feedback WHERE id = ? LIMIT 1', [result.insertId]);
  ok(res, rows[0]);
}));

app.post('/api/proof-uploads', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  const imageUrls = req.body.imageUrls || [];
  const result = await query(
    `INSERT INTO proof_uploads (user_id, product_id, kind, image_urls, note, status)
     VALUES (?, ?, ?, CAST(? AS JSON), ?, 'submitted')`,
    [
      user.id,
      req.body.productId || null,
      req.body.kind || 'product',
      JSON.stringify(imageUrls),
      req.body.note || ''
    ]
  );
  await createMessage(user.id, '上传记录已提交', '你的实拍或截图资料已进入审核队列。', 'proof');
  ok(res, { id: result.insertId, imageUrls });
}));

app.post('/api/product-feedback/:id/review', asyncRoute(async (req, res) => {
  const reviewer = await requireAuth(req, ['captain', 'admin']);
  const action = normalizeReviewAction(req.body.action);
  const note = String(req.body.note || '');
  const rows = await query('SELECT * FROM product_feedback WHERE id = ? LIMIT 1', [req.params.id]);
  if (!rows[0]) return res.status(404).json({ ok: false, error: 'FEEDBACK_NOT_FOUND' });
  await query(
    `UPDATE product_feedback
     SET status = ?, review_note = ?, reviewed_by = ?, reviewed_at = CURRENT_TIMESTAMP
     WHERE id = ?`,
    [action, note, reviewer.id, req.params.id]
  );
  await query(
    'INSERT INTO review_records (reviewer_id, target_type, target_id, action, note) VALUES (?, ?, ?, ?, ?)',
    [reviewer.id, 'product_feedback', req.params.id, action, note]
  );
  await createMessage(rows[0].user_id, '反馈审核已更新', action === 'approved' ? '你的反馈已通过审核，贡献值已更新。' : note || '你的反馈审核状态已更新。', 'review');
  const updated = await query('SELECT * FROM product_feedback WHERE id = ? LIMIT 1', [req.params.id]);
  ok(res, updated[0]);
}));

app.post('/api/product-recommendations', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  const name = String(req.body.name || '').trim();
  if (!name) return res.status(400).json({ ok: false, error: 'NAME_REQUIRED' });
  const result = await query(
    `INSERT INTO product_recommendations
       (user_id, team_id, name, category, image_urls, channel, reference_price, reason, relation_text, status)
     VALUES (?, ?, ?, ?, CAST(? AS JSON), ?, ?, ?, ?, 'submitted')`,
    [
      user.id,
      req.body.teamId || null,
      name,
      req.body.category || '',
      JSON.stringify(req.body.imageUrls || []),
      req.body.channel || '',
      req.body.referencePrice || '',
      req.body.reason || '',
      req.body.relation || ''
    ]
  );
  await createMessage(user.id, '产品推荐已提交', '你的产品推荐已提交给队长确认。', 'recommendation');
  const rows = await query('SELECT * FROM product_recommendations WHERE id = ? LIMIT 1', [result.insertId]);
  ok(res, rows[0]);
}));

app.post('/api/product-recommendations/:id/review', asyncRoute(async (req, res) => {
  const reviewer = await requireAuth(req, ['captain', 'admin']);
  const action = normalizeReviewAction(req.body.action);
  const note = String(req.body.note || '');
  const rows = await query('SELECT * FROM product_recommendations WHERE id = ? LIMIT 1', [req.params.id]);
  if (!rows[0]) return res.status(404).json({ ok: false, error: 'RECOMMENDATION_NOT_FOUND' });
  await query(
    `UPDATE product_recommendations
     SET status = ?, review_note = ?, reviewed_by = ?, reviewed_at = CURRENT_TIMESTAMP
     WHERE id = ?`,
    [action, note, reviewer.id, req.params.id]
  );
  await query(
    'INSERT INTO review_records (reviewer_id, target_type, target_id, action, note) VALUES (?, ?, ?, ?, ?)',
    [reviewer.id, 'product_recommendation', req.params.id, action, note]
  );
  if (action === 'approved') {
    await query(
      `INSERT INTO products (name, subtitle, status, bonus_pool, participants, want_count, feedback_count, current_team_id)
       VALUES (?, ?, 'collecting', 0, 0, 0, 0, ?)`,
      [rows[0].name, rows[0].reason || rows[0].category || '', rows[0].team_id || null]
    );
  }
  await createMessage(rows[0].user_id, '产品推荐审核已更新', action === 'approved' ? '你的推荐已通过，产品已进入产品库。' : note || '你的产品推荐审核状态已更新。', 'review');
  const updated = await query('SELECT * FROM product_recommendations WHERE id = ? LIMIT 1', [req.params.id]);
  ok(res, updated[0]);
}));

app.get('/api/certificates', asyncRoute(async (req, res) => {
  const userId = Number(req.query.userId || defaultUserId);
  const rows = await query(
    `SELECT c.id, c.title, c.description, c.progress, c.required_count AS requiredCount,
            c.status, c.issued_at AS issuedAt, t.name AS teamName
     FROM certificates c
     LEFT JOIN teams t ON t.id = c.team_id
     WHERE c.user_id = ?
     ORDER BY c.id ASC`,
    [userId]
  );
  ok(res, rows);
}));

app.get('/api/certificates/:id', asyncRoute(async (req, res) => {
  const rows = await query(
    `SELECT c.id, c.title, c.description, c.progress, c.required_count AS requiredCount,
            c.status, c.issued_at AS issuedAt, t.name AS teamName
     FROM certificates c
     LEFT JOIN teams t ON t.id = c.team_id
     WHERE c.id = ?
     LIMIT 1`,
    [req.params.id]
  );
  if (!rows[0]) return res.status(404).json({ ok: false, error: 'CERTIFICATE_NOT_FOUND' });
  ok(res, rows[0]);
}));

app.get('/api/messages', asyncRoute(async (req, res) => {
  const userId = Number(req.query.userId || defaultUserId);
  const rows = await query(
    `SELECT id, title, content, type, is_read AS isRead, created_at AS createdAt
     FROM messages
     WHERE user_id = ?
     ORDER BY is_read ASC, id DESC`,
    [userId]
  );
  ok(res, rows);
}));

app.get('/api/messages/:id', asyncRoute(async (req, res) => {
  const rows = await query(
    `SELECT id, title, content, type, is_read AS isRead, created_at AS createdAt
     FROM messages
     WHERE id = ?
     LIMIT 1`,
    [req.params.id]
  );
  if (!rows[0]) return res.status(404).json({ ok: false, error: 'MESSAGE_NOT_FOUND' });
  ok(res, rows[0]);
}));

app.patch('/api/messages/:id/read', asyncRoute(async (req, res) => {
  await query('UPDATE messages SET is_read = 1 WHERE id = ?', [req.params.id]);
  const rows = await query(
    `SELECT id, title, content, type, is_read AS isRead, created_at AS createdAt
     FROM messages
     WHERE id = ?
     LIMIT 1`,
    [req.params.id]
  );
  ok(res, rows[0]);
}));

app.get('/api/captain/dashboard', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['captain', 'admin']);
  const [teams, pendingFeedback, pendingRecommendations, messages] = await Promise.all([
    query(
      `SELECT id, name, slogan, bonus_pool AS bonusPool, monthly_product_limit AS monthlyProductLimit,
              (SELECT COUNT(*) FROM team_members all_tm WHERE all_tm.team_id = teams.id) AS memberCount,
              active_count AS activeCount, ranking
       FROM teams
       WHERE leader_user_id = ? OR ? = 'admin'
       ORDER BY is_pinned DESC, id ASC`,
      [user.id, user.role]
    ),
    query(
      `SELECT f.id, f.user_id AS userId, f.product_id AS productId, p.name AS productName, u.nickname,
              f.duration, f.likes, f.dislikes, f.image_urls AS imageUrls, f.proof_urls AS proofUrls,
              f.status, f.review_note AS reviewNote, f.created_at AS createdAt
       FROM product_feedback f
       JOIN products p ON p.id = f.product_id
       JOIN users u ON u.id = f.user_id
       WHERE f.status IN ('submitted', 'supplement')
       ORDER BY f.id DESC
       LIMIT 50`
    ),
    query(
      `SELECT r.id, r.user_id AS userId, r.team_id AS teamId, t.name AS teamName, r.name, r.category,
              r.image_urls AS imageUrls, r.channel, r.reference_price AS referencePrice,
              r.reason, r.relation_text AS relation, r.status, r.review_note AS reviewNote,
              r.created_at AS createdAt
       FROM product_recommendations r
       LEFT JOIN teams t ON t.id = r.team_id
       WHERE r.status IN ('submitted', 'supplement')
       ORDER BY r.id DESC
       LIMIT 50`
    ),
    query(
      `SELECT id, title, content, type, is_read AS isRead, created_at AS createdAt
       FROM messages
       WHERE user_id = ?
       ORDER BY id DESC
       LIMIT 20`,
      [user.id]
    )
  ]);
  ok(res, { teams, pendingFeedback, pendingRecommendations, messages });
}));

app.patch('/api/captain/teams/:id/settings', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['captain', 'admin']);
  const teamId = Number(req.params.id);
  const teams = await query('SELECT * FROM teams WHERE id = ? AND (leader_user_id = ? OR ? = "admin") LIMIT 1', [teamId, user.id, user.role]);
  if (!teams[0]) return res.status(404).json({ ok: false, error: 'TEAM_NOT_FOUND' });
  await query('UPDATE teams SET slogan = COALESCE(?, slogan) WHERE id = ?', [req.body.slogan ?? null, teamId]);
  const rows = await query('SELECT id, name, slogan, bonus_pool AS bonusPool, monthly_product_limit AS monthlyProductLimit, (SELECT COUNT(*) FROM team_members WHERE team_id = teams.id) AS memberCount, active_count AS activeCount, ranking FROM teams WHERE id = ?', [teamId]);
  ok(res, rows[0]);
}));

app.patch('/api/captain/teams/:id/rewards', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['captain', 'admin']);
  const teamId = Number(req.params.id);
  const teams = await query('SELECT * FROM teams WHERE id = ? AND (leader_user_id = ? OR ? = "admin") LIMIT 1', [teamId, user.id, user.role]);
  if (!teams[0]) return res.status(404).json({ ok: false, error: 'TEAM_NOT_FOUND' });
  await query(
    'UPDATE teams SET bonus_pool = COALESCE(?, bonus_pool), monthly_product_limit = COALESCE(?, monthly_product_limit) WHERE id = ?',
    [req.body.bonusPool ?? null, req.body.monthlyProductLimit ?? null, teamId]
  );
  const rows = await query('SELECT id, name, slogan, bonus_pool AS bonusPool, monthly_product_limit AS monthlyProductLimit, (SELECT COUNT(*) FROM team_members WHERE team_id = teams.id) AS memberCount, active_count AS activeCount, ranking FROM teams WHERE id = ?', [teamId]);
  ok(res, rows[0]);
}));

app.get('/api/addresses', asyncRoute(async (req, res) => {
  const userId = Number(req.query.userId || defaultUserId);
  const rows = await query(`
    SELECT id, receiver_name AS receiverName, phone, province, city, district, detail,
           poi_name AS poiName, longitude, latitude, label, is_default AS isDefault
    FROM addresses
    WHERE user_id = ?
    ORDER BY is_default DESC, updated_at DESC, id DESC
  `, [userId]);
  ok(res, rows);
}));

app.post('/api/addresses', asyncRoute(async (req, res) => {
  const userId = Number(req.body.userId || defaultUserId);
  const data = req.body || {};
  const result = await query(`
    INSERT INTO addresses
      (user_id, receiver_name, phone, province, city, district, detail, poi_name, longitude, latitude, label, is_default)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
  `, [
    userId,
    data.receiverName || '',
    data.phone || '',
    data.province || '',
    data.city || '',
    data.district || '',
    data.detail || '',
    data.poiName || '',
    data.longitude || null,
    data.latitude || null,
    data.label || '家',
    data.isDefault ? 1 : 0
  ]);
  if (data.isDefault) {
    await query('UPDATE addresses SET is_default = 0 WHERE user_id = ? AND id <> ?', [userId, result.insertId]);
  }
  ok(res, { id: result.insertId });
}));

app.patch('/api/addresses/:id/default', asyncRoute(async (req, res) => {
  const userId = Number(req.body.userId || defaultUserId);
  const id = Number(req.params.id);
  await query('UPDATE addresses SET is_default = 0 WHERE user_id = ?', [userId]);
  await query('UPDATE addresses SET is_default = 1 WHERE user_id = ? AND id = ?', [userId, id]);
  ok(res, { id, isDefault: true });
}));

app.get('/api/souvenir/current', asyncRoute(async (_req, res) => {
  const rows = await query(`
    SELECT s.id, s.team_id AS teamId, s.name, s.image_url AS imageUrl, s.quota_total AS quotaTotal,
           s.quota_left AS quotaLeft, s.description, t.name AS teamName
    FROM souvenirs s
    JOIN teams t ON t.id = s.team_id
    ORDER BY s.id ASC
    LIMIT 1
  `);
  ok(res, rows[0] || null);
}));

app.post('/api/souvenir/claims', asyncRoute(async (req, res) => {
  const userId = Number(req.body.userId || defaultUserId);
  const souvenirId = Number(req.body.souvenirId || 1);
  const addressId = Number(req.body.addressId);
  if (!addressId) return res.status(400).json({ ok: false, error: 'ADDRESS_REQUIRED' });

  const result = await query(
    `INSERT INTO souvenir_claims (user_id, souvenir_id, address_id, status)
     VALUES (?, ?, ?, 'submitted')`,
    [userId, souvenirId, addressId]
  );
  await query('UPDATE souvenirs SET quota_left = GREATEST(quota_left - 1, 0) WHERE id = ?', [souvenirId]);
  ok(res, { id: result.insertId, status: 'submitted' });
}));

app.use((req, res) => {
  res.status(404).json({ ok: false, error: 'NOT_FOUND', path: req.path });
});

app.use((err, _req, res, _next) => {
  console.error(err);
  const status = err.status || 500;
  res.status(status).json({
    ok: false,
    error: status >= 500 ? 'SERVER_ERROR' : err.message,
    message: err.message
  });
});

app.listen(port, host, () => {
  console.log(`kanzhong-dui-api listening at http://${host}:${port}`);
});
