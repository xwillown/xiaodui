import express from 'express';
import cors from 'cors';
import dotenv from 'dotenv';
import crypto from 'node:crypto';
import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { pool, query } from './db.js';

dotenv.config();

const app = express();
const port = Number(process.env.PORT || 8118);
const host = process.env.HOST || '127.0.0.1';
const __dirname = path.dirname(fileURLToPath(import.meta.url));
const uploadDir = process.env.UPLOAD_DIR
  ? path.resolve(process.env.UPLOAD_DIR)
  : path.resolve(__dirname, '..', 'uploads');
const publicApiBase = process.env.PUBLIC_API_BASE || '/dui/api';
const certificateStyleCodes = new Set([
  'gold-classic',
  'rose-warm',
  'jade-fresh',
  'blue-trust',
  'purple-dream',
  'red-honor',
  'cream-elegant',
  'black-gold',
  'green-nature',
  'silver-modern'
]);

app.use(cors({ origin: true, credentials: true }));
app.use('/api/uploads', express.static(uploadDir));
app.use('/dui/api/uploads', express.static(uploadDir));
app.use(express.json({ limit: '8mb' }));

function ok(res, data = {}, meta = {}) {
  res.json({ ok: true, data, ...meta });
}

function asyncRoute(handler) {
  return (req, res, next) => Promise.resolve(handler(req, res, next)).catch(next);
}

function readLimit(value, fallback = 100, max = 200) {
  const parsed = Number(value || fallback);
  if (!Number.isFinite(parsed)) return fallback;
  return Math.min(Math.max(Math.floor(parsed), 1), max);
}

function normalizeCertificateStyle(value = '') {
  const style = String(value || '').trim();
  return certificateStyleCodes.has(style) ? style : 'gold-classic';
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

function sanitizeUsername(username) {
  return String(username || '').trim();
}

function requestUsername(body = {}) {
  return sanitizeUsername(body.username || body.phone);
}

function isValidUsername(username) {
  return username.length >= 2 && username.length <= 32;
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

async function optionalAuth(req) {
  const header = req.get('authorization') || '';
  const token = header.replace(/^Bearer\s+/i, '').trim();
  if (!token) return null;
  const rows = await query(
    `SELECT s.user_id AS userId
     FROM auth_sessions s
     JOIN users u ON u.id = s.user_id
     WHERE s.token_hash = ? AND s.expires_at > NOW() AND u.status = 'active'
     LIMIT 1`,
    [tokenHash(token)]
  );
  if (!rows[0]) return null;
  await query('UPDATE auth_sessions SET last_seen_at = CURRENT_TIMESTAMP WHERE token_hash = ?', [tokenHash(token)]);
  return loadUser(rows[0].userId);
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

async function ensureProofReviewColumns() {
  const rows = await query(
    `SELECT COLUMN_NAME AS columnName
     FROM information_schema.COLUMNS
     WHERE TABLE_SCHEMA = DATABASE()
       AND TABLE_NAME = 'proof_uploads'
       AND COLUMN_NAME IN ('review_note', 'reviewed_by', 'reviewed_at')`
  );
  const columns = new Set(rows.map((row) => row.columnName));
  if (!columns.has('review_note')) {
    await query('ALTER TABLE proof_uploads ADD COLUMN review_note TEXT NULL');
  }
  if (!columns.has('reviewed_by')) {
    await query('ALTER TABLE proof_uploads ADD COLUMN reviewed_by BIGINT NULL');
  }
  if (!columns.has('reviewed_at')) {
    await query('ALTER TABLE proof_uploads ADD COLUMN reviewed_at TIMESTAMP NULL');
  }
}

async function ensureRecommendationProductColumn() {
  const rows = await query(
    `SELECT COLUMN_NAME AS columnName
     FROM information_schema.COLUMNS
     WHERE TABLE_SCHEMA = DATABASE()
       AND TABLE_NAME = 'product_recommendations'
       AND COLUMN_NAME = 'created_product_id'`
  );
  if (!rows[0]) {
    await query('ALTER TABLE product_recommendations ADD COLUMN created_product_id BIGINT NULL');
  }
}

async function ensureTeamCaptainPhotoColumn() {
  const rows = await query(
    `SELECT COLUMN_NAME AS columnName
     FROM information_schema.COLUMNS
     WHERE TABLE_SCHEMA = DATABASE()
       AND TABLE_NAME = 'teams'
       AND COLUMN_NAME = 'captain_photo_url'`
  );
  if (!rows[0]) {
    await query('ALTER TABLE teams ADD COLUMN captain_photo_url VARCHAR(500) DEFAULT NULL AFTER avatar_url');
  }
}

async function ensureCaptainPhotosTable() {
  await query(`
    CREATE TABLE IF NOT EXISTS captain_photos (
      id BIGINT PRIMARY KEY AUTO_INCREMENT,
      user_id BIGINT NOT NULL,
      photo_url VARCHAR(500) NOT NULL,
      is_primary TINYINT(1) NOT NULL DEFAULT 0,
      status VARCHAR(40) NOT NULL DEFAULT 'active',
      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
      updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
      INDEX idx_captain_photos_user (user_id, status, is_primary, id)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
  `);
  await ensureTeamCaptainPhotoColumn();
  await query(`
    INSERT INTO captain_photos (user_id, photo_url, is_primary)
    SELECT t.leader_user_id, t.captain_photo_url, 1
    FROM teams t
    WHERE t.leader_user_id IS NOT NULL
      AND t.captain_photo_url IS NOT NULL
      AND t.captain_photo_url <> ''
      AND NOT EXISTS (
        SELECT 1
        FROM captain_photos cp
        WHERE cp.user_id = t.leader_user_id
          AND cp.photo_url = t.captain_photo_url
      )
  `);
}

function captainPhotoSql(alias = 't') {
  return `COALESCE((
    SELECT cp.photo_url
    FROM captain_photos cp
    WHERE cp.user_id = ${alias}.leader_user_id
      AND cp.status = 'active'
    ORDER BY cp.is_primary DESC, cp.id DESC
    LIMIT 1
  ), ${alias}.captain_photo_url)`;
}

function certificateCaptainPhotoSql(productAlias = 'p', teamAlias = 't') {
  return `COALESCE((
    SELECT cp.photo_url
    FROM captain_photos cp
    WHERE cp.id = ${productAlias}.certificate_captain_photo_id
      AND cp.status = 'active'
    LIMIT 1
  ), ${captainPhotoSql(teamAlias)})`;
}

async function ensureCertificateProfileColumns() {
  const rows = await query(
    `SELECT COLUMN_NAME AS columnName
     FROM information_schema.COLUMNS
     WHERE TABLE_SCHEMA = DATABASE()
       AND TABLE_NAME = 'certificates'
       AND COLUMN_NAME IN (
         'source_product_id', 'certificate_no', 'version', 'recipient_name', 'award_title',
         'category_text', 'source_type', 'source_id', 'certificate_style',
         'certificate_avatar_enabled', 'personal_photo_url'
       )`
  );
  const columns = new Set(rows.map((row) => row.columnName));
  if (!columns.has('source_product_id')) {
    await query('ALTER TABLE certificates ADD COLUMN source_product_id BIGINT DEFAULT NULL AFTER description');
  }
  if (!columns.has('certificate_no')) {
    await query('ALTER TABLE certificates ADD COLUMN certificate_no VARCHAR(64) DEFAULT NULL AFTER source_product_id');
  }
  if (!columns.has('version')) {
    await query('ALTER TABLE certificates ADD COLUMN version INT NOT NULL DEFAULT 1 AFTER certificate_no');
  }
  if (!columns.has('recipient_name')) {
    await query('ALTER TABLE certificates ADD COLUMN recipient_name VARCHAR(120) DEFAULT NULL AFTER version');
  }
  if (!columns.has('award_title')) {
    await query('ALTER TABLE certificates ADD COLUMN award_title VARCHAR(160) DEFAULT NULL AFTER recipient_name');
  }
  if (!columns.has('category_text')) {
    await query('ALTER TABLE certificates ADD COLUMN category_text VARCHAR(160) DEFAULT NULL AFTER award_title');
  }
  if (!columns.has('source_type')) {
    await query('ALTER TABLE certificates ADD COLUMN source_type VARCHAR(40) DEFAULT NULL AFTER category_text');
  }
  if (!columns.has('source_id')) {
    await query('ALTER TABLE certificates ADD COLUMN source_id BIGINT DEFAULT NULL AFTER source_type');
  }
  if (!columns.has('certificate_style')) {
    await query("ALTER TABLE certificates ADD COLUMN certificate_style VARCHAR(40) NOT NULL DEFAULT 'gold-classic' AFTER source_product_id");
  }
  if (!columns.has('certificate_avatar_enabled')) {
    await query('ALTER TABLE certificates ADD COLUMN certificate_avatar_enabled TINYINT(1) NOT NULL DEFAULT 0 AFTER certificate_style');
  }
  if (!columns.has('personal_photo_url')) {
    await query('ALTER TABLE certificates ADD COLUMN personal_photo_url VARCHAR(500) DEFAULT NULL AFTER certificate_avatar_enabled');
  }
  const indexRows = await query(
    `SELECT INDEX_NAME AS indexName
     FROM information_schema.STATISTICS
     WHERE TABLE_SCHEMA = DATABASE()
       AND TABLE_NAME = 'certificates'
       AND INDEX_NAME IN ('idx_certificates_lookup', 'idx_certificates_version')`
  );
  const indexes = new Set(indexRows.map((row) => row.indexName));
  if (!indexes.has('idx_certificates_lookup')) {
    await query('ALTER TABLE certificates ADD INDEX idx_certificates_lookup (certificate_no)');
  }
  if (!indexes.has('idx_certificates_version')) {
    await query('ALTER TABLE certificates ADD INDEX idx_certificates_version (user_id, team_id, version)');
  }
  await backfillCertificateProfiles();
}

async function backfillCertificateProfiles() {
  const rows = await query(
    `SELECT c.id, c.user_id AS userId, c.team_id AS teamId, c.certificate_no AS certificateNo,
            c.version, c.recipient_name AS recipientName, c.award_title AS awardTitle,
            c.category_text AS categoryText, c.issued_at AS issuedAt, u.nickname,
            t.name AS teamName, p.name AS productName, p.subtitle, p.brand_name AS brandName
     FROM certificates c
     LEFT JOIN users u ON u.id = c.user_id
     LEFT JOIN teams t ON t.id = c.team_id
     LEFT JOIN products p ON p.id = c.source_product_id
     WHERE c.certificate_no IS NULL
        OR c.recipient_name IS NULL
        OR c.award_title IS NULL
        OR c.category_text IS NULL
     LIMIT 200`
  );
  for (const row of rows) {
    const issuedAt = row.issuedAt || new Date();
    const certificateNo = row.certificateNo || generateCertificateNo(issuedAt);
    const recipientName = row.recipientName || row.nickname || `用户${row.userId}`;
    const awardTitle = row.awardTitle || `${new Date(issuedAt).getFullYear()}年度品质生活 荣誉体验官`;
    const categoryText = row.categoryText || deriveCertificateCategory(row);
    await query(
      `UPDATE certificates
       SET certificate_no = COALESCE(certificate_no, ?),
           version = CASE WHEN version IS NULL OR version < 1 THEN 1 ELSE version END,
           recipient_name = COALESCE(recipient_name, ?),
           award_title = COALESCE(award_title, ?),
           category_text = COALESCE(category_text, ?)
       WHERE id = ?`,
      [certificateNo, recipientName, awardTitle, categoryText, row.id]
    );
  }
}

async function ensureSouvenirStatusColumn() {
  const rows = await query(
    `SELECT COLUMN_NAME AS columnName
     FROM information_schema.COLUMNS
     WHERE TABLE_SCHEMA = DATABASE()
       AND TABLE_NAME = 'souvenirs'
       AND COLUMN_NAME = 'status'`
  );
  if (!rows[0]) {
    await query("ALTER TABLE souvenirs ADD COLUMN status VARCHAR(40) NOT NULL DEFAULT 'active' AFTER description");
  }
}

async function refreshProductCounters(productId) {
  if (!productId) return;
  await query(
    `UPDATE products p
     SET participants = (
           SELECT COUNT(DISTINCT pp.user_id)
           FROM product_participants pp
           WHERE pp.product_id = p.id
         ),
         want_count = (
           SELECT COUNT(*)
           FROM product_participants pp
           WHERE pp.product_id = p.id AND pp.intent = 'want'
         ),
         feedback_count = (
           SELECT COUNT(*)
           FROM product_feedback f
           WHERE f.product_id = p.id AND f.status = 'approved'
         )
     WHERE p.id = ?`,
    [productId]
  );
}

function normalizeReviewAction(action) {
  const value = String(action || '').trim();
  if (['approved', 'rejected', 'supplement'].includes(value)) return value;
  const error = new Error('INVALID_REVIEW_ACTION');
  error.status = 400;
  throw error;
}

function generateCertificateNo(value = new Date()) {
  const date = new Date(value);
  const yyyy = date.getFullYear();
  const mm = String(date.getMonth() + 1).padStart(2, '0');
  const dd = String(date.getDate()).padStart(2, '0');
  const suffix = crypto.randomBytes(4).toString('hex').toUpperCase();
  return `XF-${yyyy}${mm}${dd}-${suffix}`;
}

function deriveCertificateCategory(row = {}) {
  const brand = String(row.brandName || '').trim();
  const subtitle = String(row.subtitle || '').trim();
  const productName = String(row.productName || row.name || '').trim();
  if (subtitle && subtitle.length <= 24) return subtitle;
  if (brand) return brand;
  if (productName) return productName.slice(0, 24);
  return '品质生活';
}

async function issueCertificateVersion({ userId, productId, sourceType, sourceId }) {
  if (!userId || !productId) return null;
  await ensureCertificateProfileColumns();
  await ensureProductFeaturedColumn();
  await ensureCaptainPhotosTable();
  const rows = await query(
    `SELECT p.id AS productId, p.name AS productName, p.subtitle, p.brand_name AS brandName,
            p.current_team_id AS teamId, p.certificate_style AS certificateStyle,
            p.certificate_avatar_enabled AS certificateAvatarEnabled,
            u.nickname, t.name AS teamName
     FROM products p
     LEFT JOIN users u ON u.id = ?
     LEFT JOIN teams t ON t.id = p.current_team_id
     WHERE p.id = ?
     LIMIT 1`,
    [userId, productId]
  );
  const product = rows[0];
  if (!product?.teamId) return null;
  const duplicate = await query(
    'SELECT id FROM certificates WHERE source_type = ? AND source_id = ? AND user_id = ? LIMIT 1',
    [sourceType, sourceId, userId]
  );
  if (duplicate[0]) return duplicate[0];
  const versionRows = await query(
    'SELECT COALESCE(MAX(version), 0) + 1 AS nextVersion FROM certificates WHERE user_id = ? AND team_id = ?',
    [userId, product.teamId]
  );
  const version = Number(versionRows[0]?.nextVersion || 1);
  const now = new Date();
  const certificateNo = generateCertificateNo(now);
  const recipientName = product.nickname || `用户${userId}`;
  const awardTitle = `${now.getFullYear()}年度品质生活 荣誉体验官`;
  const categoryText = deriveCertificateCategory(product);
  const certificateStyle = normalizeCertificateStyle(product.certificateStyle);
  const certificateAvatarEnabled = Number(product.certificateAvatarEnabled || 0) === 1 ? 1 : 0;
  const result = await query(
    `INSERT INTO certificates
       (user_id, team_id, title, description, source_product_id, certificate_no, version,
        recipient_name, award_title, category_text, source_type, source_id,
        certificate_style, certificate_avatar_enabled, progress, required_count, status, issued_at)
     VALUES (?, ?, '荣誉证书', '你的反馈是我们最大的鼓励，从此我们都是一家人。', ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, 1, 'unlocked', CURRENT_TIMESTAMP)`,
    [
      userId,
      product.teamId,
      productId,
      certificateNo,
      version,
      recipientName,
      awardTitle,
      categoryText,
      sourceType,
      sourceId,
      certificateStyle,
      certificateAvatarEnabled
    ]
  );
  return {
    id: result.insertId,
    certificateNo,
    version,
    recipientName,
    awardTitle,
    categoryText
  };
}

async function applyApprovedFeedbackReward(feedback) {
  if (!feedback?.user_id || !feedback?.product_id) return;
  await ensureCertificateProfileColumns();
  await ensureProductFeaturedColumn();
  const productRows = await query(
    `SELECT current_team_id AS teamId, certificate_style AS certificateStyle,
            certificate_avatar_enabled AS certificateAvatarEnabled,
            certificate_captain_photo_id AS certificateCaptainPhotoId
     FROM products
     WHERE id = ?
     LIMIT 1`,
    [feedback.product_id]
  );
  const teamId = productRows[0]?.teamId || null;
  if (!teamId) return;
  const certificateStyle = normalizeCertificateStyle(productRows[0]?.certificateStyle);
  const certificateAvatarEnabled = Number(productRows[0]?.certificateAvatarEnabled || 0) === 1 ? 1 : 0;

  const progressRows = await query(
    `SELECT COUNT(*) AS count
     FROM product_feedback f
     JOIN products p ON p.id = f.product_id
     WHERE f.user_id = ? AND p.current_team_id = ? AND f.status = 'approved'`,
    [feedback.user_id, teamId]
  );
  const progress = Number(progressRows[0]?.count || 0);
  const activeRows = await query(
    `SELECT COUNT(DISTINCT f.product_id) AS count
     FROM product_feedback f
     JOIN products p ON p.id = f.product_id
     WHERE f.user_id = ? AND p.current_team_id = ? AND f.status = 'approved'`,
    [feedback.user_id, teamId]
  );
  const activeProducts = Number(activeRows[0]?.count || 0);

  await query(
    `INSERT INTO team_members (user_id, team_id, role, contribution, ranking, active_products, pinned)
     VALUES (?, ?, 'member', 20, 0, ?, 0)
     ON DUPLICATE KEY UPDATE
       contribution = contribution + 20,
       active_products = VALUES(active_products),
       updated_at = CURRENT_TIMESTAMP`,
    [feedback.user_id, teamId, activeProducts]
  );

  const certificateRows = await query(
    `SELECT id, required_count AS requiredCount, status
     FROM certificates
     WHERE user_id = ? AND team_id = ? AND title = '真实体验官证书'
     ORDER BY id ASC
     LIMIT 1`,
    [feedback.user_id, teamId]
  );
  const requiredCount = Number(certificateRows[0]?.requiredCount || 3);
  const unlocked = progress >= requiredCount;
  const wasUnlocked = certificateRows[0]?.status === 'unlocked';
  if (certificateRows[0]) {
    await query(
      `UPDATE certificates
       SET progress = ?, status = ?,
           source_product_id = CASE WHEN ? = 1 THEN source_product_id ELSE ? END,
           certificate_style = CASE WHEN ? = 1 THEN certificate_style ELSE ? END,
           certificate_avatar_enabled = CASE WHEN ? = 1 THEN certificate_avatar_enabled ELSE ? END,
           issued_at = CASE WHEN ? = 1 AND issued_at IS NULL THEN CURRENT_TIMESTAMP ELSE issued_at END
       WHERE id = ?`,
      [
        progress,
        unlocked ? 'unlocked' : 'progressing',
        wasUnlocked ? 1 : 0,
        feedback.product_id,
        wasUnlocked ? 1 : 0,
        certificateStyle,
        wasUnlocked ? 1 : 0,
        certificateAvatarEnabled,
        unlocked ? 1 : 0,
        certificateRows[0].id
      ]
    );
  } else {
    await query(
      `INSERT INTO certificates (user_id, team_id, title, description, source_product_id, certificate_style, certificate_avatar_enabled, progress, required_count, status, issued_at)
       VALUES (?, ?, '真实体验官证书', '完成 3 条真实反馈后获得', ?, ?, ?, ?, 3, ?, CASE WHEN ? = 1 THEN CURRENT_TIMESTAMP ELSE NULL END)`,
      [
        feedback.user_id,
        teamId,
        feedback.product_id,
        certificateStyle,
        certificateAvatarEnabled,
        progress,
        unlocked ? 'unlocked' : 'progressing',
        unlocked ? 1 : 0
      ]
    );
  }
  if (unlocked && !wasUnlocked) {
    await createMessage(
      feedback.user_id,
      '真实体验官证书已解锁',
      '你的真实反馈数量已达标，真实体验官证书已解锁，可前往证书页面查看。',
      'certificate_unlocked'
    );
  }
  const issued = await issueCertificateVersion({
    userId: feedback.user_id,
    productId: feedback.product_id,
    sourceType: 'feedback',
    sourceId: feedback.id
  });
  if (issued?.certificateNo) {
    await createMessage(
      feedback.user_id,
      `荣誉证书第 ${issued.version} 版已生成`,
      `你的证书编号为 ${issued.certificateNo}，可前往证书页面查看和保存。`,
      'certificate_issued'
    );
  }
}

async function ensureCanManageTeam(user, teamId) {
  if (user.role === 'admin') return;
  if (!teamId) {
    const error = new Error('TEAM_SCOPE_REQUIRED');
    error.status = 403;
    throw error;
  }
  const rows = await query('SELECT id FROM teams WHERE id = ? AND leader_user_id = ? LIMIT 1', [teamId, user.id]);
  if (!rows[0]) {
    const error = new Error('FORBIDDEN');
    error.status = 403;
    throw error;
  }
}

async function ensureCanSubmitForProduct(user, productId) {
  const rows = await query(
    `SELECT id, current_team_id AS teamId
     FROM products
     WHERE id = ?
     LIMIT 1`,
    [productId]
  );
  const product = rows[0];
  if (!product) {
    const error = new Error('PRODUCT_NOT_FOUND');
    error.status = 404;
    error.publicMessage = '产品不存在';
    throw error;
  }
  if (!product.teamId || user.role === 'admin') return product;

  const memberRows = await query(
    'SELECT role FROM team_members WHERE user_id = ? AND team_id = ? LIMIT 1',
    [user.id, product.teamId]
  );
  if (!memberRows[0]) {
    const error = new Error('TEAM_NOT_JOINED');
    error.status = 403;
    error.publicMessage = '请先加入产品所属小队再提交资料';
    throw error;
  }
  return product;
}

async function listCaptainSouvenirClaims(user) {
  return query(
    `SELECT c.id, c.user_id AS userId, c.souvenir_id AS souvenirId, c.address_id AS addressId,
            c.status, c.created_at AS createdAt, c.updated_at AS updatedAt,
            s.name AS souvenirName, s.team_id AS teamId, s.image_url AS souvenirImageUrl,
            t.name AS teamName, u.nickname, u.phone AS username,
            a.receiver_name AS receiverName, a.phone AS receiverPhone,
            a.province, a.city, a.district, a.detail, a.label
     FROM souvenir_claims c
     JOIN souvenirs s ON s.id = c.souvenir_id
     JOIN teams t ON t.id = s.team_id
     JOIN users u ON u.id = c.user_id
     JOIN addresses a ON a.id = c.address_id
     WHERE ? = 'admin' OR t.leader_user_id = ?
     ORDER BY FIELD(c.status, 'submitted', 'approved', 'shipped', 'rejected'), c.id DESC
     LIMIT 100`,
    [user.role, user.id]
  );
}

async function listCaptainProofUploads(user) {
  await ensureProofReviewColumns();
  return query(
    `SELECT u.id, u.user_id AS userId, u.product_id AS productId, u.kind,
            u.image_urls AS imageUrls, u.note, u.status, u.review_note AS reviewNote,
            u.created_at AS createdAt, u.reviewed_at AS reviewedAt,
            user.nickname, user.phone AS username,
            p.name AS productName, p.current_team_id AS teamId, t.name AS teamName
     FROM proof_uploads u
     JOIN users user ON user.id = u.user_id
     LEFT JOIN products p ON p.id = u.product_id
     LEFT JOIN teams t ON t.id = p.current_team_id
     WHERE u.status IN ('submitted', 'supplement')
       AND (
         ? = 'admin'
         OR t.leader_user_id = ?
         OR (
           u.product_id IS NULL
           AND EXISTS (
             SELECT 1 FROM team_members tm
             JOIN teams mt ON mt.id = tm.team_id
             WHERE tm.user_id = u.user_id AND mt.leader_user_id = ?
           )
         )
       )
     ORDER BY u.id DESC
     LIMIT 80`,
    [user.role, user.id, user.id]
  );
}

const MONTHLY_PRODUCT_LIMIT_MAX = 10
const MONTHLY_PRODUCT_LIMIT_DEFAULT = 10

function cleanTeamPayload(body = {}) {
  const name = String(body.name || '').trim();
  const avatarUrl = String(body.avatarUrl || body.avatar_url || '').trim();
  const slogan = String(body.slogan || '').trim();
  const bonusPool = Math.max(0, Number(body.bonusPool || body.bonus_pool || 0));
  const rawMonthlyProductLimit = Number(body.monthlyProductLimit || body.monthly_product_limit || MONTHLY_PRODUCT_LIMIT_DEFAULT);
  const monthlyProductLimit = Math.min(
    MONTHLY_PRODUCT_LIMIT_MAX,
    Math.max(1, Number.isFinite(rawMonthlyProductLimit) ? rawMonthlyProductLimit : MONTHLY_PRODUCT_LIMIT_DEFAULT)
  );
  const memberCount = Math.max(0, Number(body.memberCount || body.member_count || 0));
  const activeCount = Math.max(0, Number(body.activeCount || body.active_count || 0));
  const ranking = Math.max(0, Number(body.ranking || 0));
  const isPinned = body.isPinned === true || body.is_pinned === true || Number(body.isPinned || body.is_pinned || 0) === 1 ? 1 : 0;
  const leaderUserId = body.leaderUserId || body.leader_user_id ? Number(body.leaderUserId || body.leader_user_id) : null;
  if (avatarUrl && !/^https?:\/\//.test(avatarUrl) && !avatarUrl.startsWith('/')) {
    const error = new Error('IMAGE_URL_INVALID');
    error.status = 400;
    throw error;
  }
  return { name, avatarUrl, slogan, bonusPool, monthlyProductLimit, memberCount, activeCount, ranking, isPinned, leaderUserId };
}

function cleanProductPayload(body = {}) {
  const name = String(body.name || '').trim();
  const subtitle = String(body.subtitle || '').trim();
  const brandName = String(body.brandName || body.brand_name || '').trim().slice(0, 120);
  const brandLogoUrl = String(body.brandLogoUrl || body.brand_logo_url || '').trim();
  const introduction = String(body.introduction || '').trim().slice(0, 2000);
  const sourceUrl = String(body.sourceUrl || body.source_url || '').trim();
  const certificateStyle = normalizeCertificateStyle(body.certificateStyle || body.certificate_style);
  const certificateAvatarEnabled = body.certificateAvatarEnabled === true
    || body.certificate_avatar_enabled === true
    || Number(body.certificateAvatarEnabled || body.certificate_avatar_enabled || 0) === 1;
  const rawCertificateCaptainPhotoId = body.certificateCaptainPhotoId ?? body.certificate_captain_photo_id ?? null;
  const certificateCaptainPhotoId = rawCertificateCaptainPhotoId ? Number(rawCertificateCaptainPhotoId) : null;
  const imageUrl = String(body.imageUrl || body.image_url || '').trim();
  const status = String(body.status || 'collecting').trim();
  const bonusPool = Math.max(0, Number(body.bonusPool || body.bonus_pool || 0));
  const currentTeamId = body.currentTeamId || body.current_team_id ? Number(body.currentTeamId || body.current_team_id) : null;
  const hasFeaturedKey = Object.prototype.hasOwnProperty.call(body, 'isFeatured') || Object.prototype.hasOwnProperty.call(body, 'is_featured');
  const rawIsFeatured = hasFeaturedKey
    ? (Object.prototype.hasOwnProperty.call(body, 'isFeatured') ? body.isFeatured : body.is_featured)
    : undefined;
  const isFeatured = rawIsFeatured === true || rawIsFeatured === 1 || rawIsFeatured === '1' || String(rawIsFeatured).toLowerCase() === 'true';
  const allowedStatuses = new Set(['collecting', 'price_voting', 'live_preview', 'active', 'ended', 'disabled']);
  for (const url of [imageUrl, brandLogoUrl]) {
    if (url && !/^https?:\/\//.test(url) && !url.startsWith('/')) {
      const error = new Error('IMAGE_URL_INVALID');
      error.status = 400;
      error.publicMessage = '图片地址格式不正确';
      throw error;
    }
  }
  if (sourceUrl && !isSafeExternalProductUrl(sourceUrl)) {
    const error = new Error('PRODUCT_URL_INVALID');
    error.status = 400;
    error.publicMessage = '商品链接格式不正确';
    throw error;
  }
  return {
    name,
    subtitle,
    brandName,
    brandLogoUrl,
    introduction,
    sourceUrl,
    certificateStyle,
    certificateAvatarEnabled,
    certificateCaptainPhotoId: Number.isFinite(certificateCaptainPhotoId) && certificateCaptainPhotoId > 0 ? Math.trunc(certificateCaptainPhotoId) : null,
    imageUrl,
    status: allowedStatuses.has(status) ? status : 'collecting',
    bonusPool,
    currentTeamId: Number.isFinite(currentTeamId) && currentTeamId > 0 ? currentTeamId : null,
    hasFeaturedKey,
    isFeatured
  };
}

function decodeHtmlEntities(value = '') {
  return String(value || '')
    .replace(/&nbsp;/gi, ' ')
    .replace(/&amp;/gi, '&')
    .replace(/&quot;/gi, '"')
    .replace(/&#39;|&apos;/gi, "'")
    .replace(/&lt;/gi, '<')
    .replace(/&gt;/gi, '>')
    .replace(/&#(\d+);/g, (_, code) => String.fromCharCode(Number(code)))
    .replace(/&#x([0-9a-f]+);/gi, (_, code) => String.fromCharCode(parseInt(code, 16)))
    .replace(/\s+/g, ' ')
    .trim();
}

function extractProductUrl(source = '') {
  const text = String(source || '').trim();
  const urlMatch = text.match(/https?:\/\/[^\s"'<>，。、“”‘’）)]+/i);
  if (!urlMatch) return '';
  return urlMatch[0].replace(/[，。,.、]+$/g, '');
}

function cleanSharedProductTitle(value = '') {
  return decodeHtmlEntities(value)
    .replace(/https?:\/\/[^\s"'<>，。、“”‘’）)]+/gi, ' ')
    .replace(/【抖音商城】|【淘宝】|【天猫】|【京东】|【小红书】|复制此条消息|长按复制|打开抖音搜索|查看商品详情/gi, ' ')
    .replace(/^[\d.:\s@]+/, '')
    .replace(/[:：]?\s*\d{1,2}\s*(?:am|pm)?$/i, '')
    .replace(/\s+/g, ' ')
    .trim();
}

function inferBrandNameFromTitle(value = '') {
  const title = decodeHtmlEntities(value);
  const slashMatch = title.match(/^([A-Za-z0-9][A-Za-z0-9 ._-]{1,24})\/([\u4e00-\u9fa5]{2,12})/);
  if (slashMatch) {
    const chineseBrand = slashMatch[2]
      .replace(/(定妆|喷雾|散粉|粉底|粉饼|口红|唇釉|面膜|精华|防晒|洁面|洗面|香水|眼影|眉笔|腮红|卸妆|洗发|沐浴|套装|囤货|便携).*$/, '')
      .trim() || slashMatch[2].slice(0, 4);
    return `${slashMatch[1].trim()}/${chineseBrand}`.slice(0, 120);
  }
  return '';
}

function inferBrandLogoUrl(brandName = '', productName = '') {
  const text = `${brandName} ${productName}`.toLowerCase();
  if (text.includes('pramy') || text.includes('柏瑞美')) return '/static/brand-logos/pramy-logo.svg';
  return '';
}

function normalizeSearchImageUrl(value = '') {
  let url = decodeHtmlEntities(String(value || '').replace(/\\\//g, '/')).trim();
  if (!url || url.includes('data:image')) return '';
  if (url.startsWith('//')) url = `https:${url}`;
  if (url.startsWith('http://')) url = `https://${url.slice(7)}`;
  if (!/^https:\/\/[^\s"'<>]+$/i.test(url)) return '';
  if (!/\.(?:png|jpe?g|webp)(?:[?#].*)?$/i.test(url)) return '';
  const lowered = url.toLowerCase();
  if (['sprite', 'favicon', 'avatar', 'qrcode', 'qr_', 'iconfont', 'blank', 'loading'].some((word) => lowered.includes(word))) return '';
  return url.slice(0, 500);
}

function scoreBrandLogoCandidate(url = '', brandName = '') {
  const lowered = url.toLowerCase();
  const brand = String(brandName || '').toLowerCase().split('/').filter(Boolean);
  let score = 0;
  if (lowered.includes('logo')) score += 30;
  if (lowered.includes('brand')) score += 10;
  if (lowered.includes('png')) score += 8;
  if (lowered.includes('baidu') || lowered.includes('bdstatic') || lowered.includes('bing')) score += 3;
  for (const part of brand) {
    if (part && lowered.includes(part)) score += 20;
  }
  if (lowered.includes('thumbnail') || lowered.includes('thumb')) score -= 8;
  return score;
}

async function fetchSearchText(url, timeoutMs = 4500) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);
  try {
    const response = await fetch(url, {
      signal: controller.signal,
      headers: {
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        accept: 'text/html,application/json,text/plain,*/*',
        'accept-language': 'zh-CN,zh;q=0.9,en;q=0.6'
      }
    });
    if (!response.ok) return '';
    return await response.text();
  } catch {
    return '';
  } finally {
    clearTimeout(timer);
  }
}

function extractLogoCandidatesFromText(text = '') {
  const source = String(text || '').replace(/\\\//g, '/');
  const candidates = [];
  const patterns = [
    /"objURL"\s*:\s*"([^"]+)"/gi,
    /"thumbURL"\s*:\s*"([^"]+)"/gi,
    /"middleURL"\s*:\s*"([^"]+)"/gi,
    /"murl"\s*:\s*"([^"]+)"/gi,
    /"turl"\s*:\s*"([^"]+)"/gi,
    /"contentUrl"\s*:\s*"([^"]+)"/gi,
    /https?:\/\/[^"'\s<>]+?\.(?:png|jpe?g|webp)(?:[?#][^"'\s<>]*)?/gi
  ];
  for (const pattern of patterns) {
    for (const match of source.matchAll(pattern)) {
      const raw = match[1] || match[0];
      const url = normalizeSearchImageUrl(raw);
      if (url) candidates.push(url);
    }
  }
  return [...new Set(candidates)];
}

async function searchBrandLogoUrl(brandName = '', productName = '') {
  const brand = decodeHtmlEntities(brandName || inferBrandNameFromTitle(productName)).trim();
  if (!brand) return '';
  const known = inferBrandLogoUrl(brand, productName);
  if (known) return known;
  const queryText = `${brand} logo 品牌标志`;
  const searchUrls = [
    `https://image.baidu.com/search/acjson?tn=resultjson_com&ipn=rj&word=${encodeURIComponent(queryText)}&pn=0&rn=12`,
    `https://www.bing.com/images/search?q=${encodeURIComponent(queryText)}&first=1`
  ];
  const candidates = [];
  for (const url of searchUrls) {
    const text = await fetchSearchText(url);
    if (!text || /Forbid spider access|antiFlag/i.test(text)) continue;
    candidates.push(...extractLogoCandidatesFromText(text));
    if (candidates.length >= 8) break;
  }
  const unique = [...new Set(candidates)];
  unique.sort((a, b) => scoreBrandLogoCandidate(b, brand) - scoreBrandLogoCandidate(a, brand));
  return unique[0] || '';
}

function inferProductCategory(value = '') {
  const text = decodeHtmlEntities(value);
  const rules = [
    ['定妆喷雾', ['定妆喷雾', '定妆', '持妆喷雾', '控油喷雾', '补水喷雾']],
    ['洗脸巾', ['洗脸巾', '洁面巾', '擦脸巾', '柔巾', '棉柔巾']],
    ['垃圾袋', ['垃圾袋', '抽绳袋', '背心袋', '清洁袋']],
    ['充电宝', ['充电宝', '移动电源', '快充', '毫安']],
    ['洞洞包', ['洞洞包', '沙滩包', '果冻包', '镂空包']],
    ['纸巾盒', ['纸巾盒', '抽纸盒', '收纳盒', '纸抽盒']],
    ['沐浴露', ['沐浴露', '沐浴乳', '沐浴啫喱', '香氛沐浴']],
    ['素颜霜', ['素颜霜', '懒人霜', '提亮霜', '裸妆霜', '隔离霜']]
  ];
  const matched = rules.find(([, words]) => words.some((word) => text.includes(word)));
  return matched?.[0] || '';
}

function buildProductIntroduction({ name = '', brandName = '', subtitle = '', price = '', sales = '', source = '', category = '' } = {}) {
  const title = decodeHtmlEntities(name).trim();
  const pieces = [];
  const categoryName = category || inferProductCategory(title);
  if (title) pieces.push(`商品名称：${title}`);
  if (brandName) pieces.push(`品牌：${brandName}`);
  if (categoryName) pieces.push(`品类：${categoryName}`);
  if (subtitle && !subtitle.includes('来自分享链接')) pieces.push(subtitle);
  if (price) pieces.push(`参考价格：${price}`);
  if (sales) pieces.push(`平台销量：${sales}`);
  if (source) pieces.push(`来源平台：${source}`);
  return pieces.join('。').slice(0, 2000);
}

function parseSharedProductText(source = '', detectedUrl = '') {
  const text = String(source || '').trim();
  const urlIndex = detectedUrl ? text.indexOf(detectedUrl) : -1;
  const candidates = [];
  if (urlIndex >= 0) {
    const afterUrl = text.slice(urlIndex + detectedUrl.length)
      .split(/长按复制|复制此条消息|打开抖音搜索|查看商品详情/i)[0];
    candidates.push(afterUrl);
  }
  candidates.push(...text.split(/\n+/));

  const title = candidates
    .map(cleanSharedProductTitle)
    .filter((item) => item.length >= 4 && /[\u4e00-\u9fa5A-Za-z]/.test(item))
    [0] || '';

  const brandName = inferBrandNameFromTitle(title);
  return {
    sourceUrl: detectedUrl,
    name: title.slice(0, 120),
    subtitle: detectedUrl ? `来自分享链接：${detectedUrl}` : '',
    brandName,
    brandLogoUrl: inferBrandLogoUrl(brandName, title),
    introduction: buildProductIntroduction({ name: title, brandName }),
    imageUrl: '',
    price: '',
    confidence: title ? 'text' : 'low'
  };
}

function isSafeExternalProductUrl(rawUrl = '') {
  try {
    const parsed = new URL(rawUrl);
    if (!['http:', 'https:'].includes(parsed.protocol)) return false;
    const hostname = parsed.hostname.toLowerCase();
    if (hostname === 'localhost' || hostname.endsWith('.localhost')) return false;
    if (/^\d+\.\d+\.\d+\.\d+$/.test(hostname)) {
      const [a, b] = hostname.split('.').map(Number);
      if (a === 10 || a === 127 || a === 0) return false;
      if (a === 172 && b >= 16 && b <= 31) return false;
      if (a === 192 && b === 168) return false;
      if (a === 169 && b === 254) return false;
    }
    return true;
  } catch {
    return false;
  }
}

function absolutizeUrl(value = '', pageUrl = '') {
  const source = String(value || '').trim();
  if (!source) return '';
  try {
    return new URL(source, pageUrl).toString();
  } catch {
    return source;
  }
}

function decodeRepeated(value = '', maxRounds = 3) {
  let current = String(value || '');
  for (let index = 0; index < maxRounds; index += 1) {
    try {
      const next = decodeURIComponent(current);
      if (next === current) break;
      current = next;
    } catch {
      break;
    }
  }
  return current;
}

function formatFenPrice(value) {
  const amount = Number(value || 0);
  if (!Number.isFinite(amount) || amount <= 0) return '';
  return `¥${(amount / 100).toFixed(2)}`;
}

function formatSalesCount(value) {
  const amount = Number(value || 0);
  if (!Number.isFinite(amount) || amount <= 0) return '';
  if (amount >= 10000) return `${(amount / 10000).toFixed(amount >= 100000 ? 0 : 1)}万`;
  return String(Math.round(amount));
}

function parseProductUrlParams(pageUrl = '') {
  try {
    const parsed = new URL(pageUrl);
    const rawGoodsDetail = parsed.searchParams.get('goods_detail');
    if (!rawGoodsDetail) return {};
    const detail = JSON.parse(decodeRepeated(rawGoodsDetail, 4));
    const image = Array.isArray(detail?.img?.url_list) ? detail.img.url_list[0] : detail?.img?.url || '';
    const title = decodeHtmlEntities(detail?.title || '');
    const brandName = inferBrandNameFromTitle(title);
    const sales = formatSalesCount(detail?.sales || detail?.sales_count);
    const subtitle = sales ? `抖音商城已售 ${sales}` : '';
    const price = formatFenPrice(detail?.min_price || detail?.max_price);
    return {
      name: title,
      subtitle,
      brandName,
      brandLogoUrl: inferBrandLogoUrl(brandName, title),
      introduction: buildProductIntroduction({
        name: title,
        brandName,
        subtitle,
        price,
        sales,
        source: '抖音商城'
      }),
      imageUrl: image || '',
      price,
      confidence: detail?.title ? 'high' : 'low'
    };
  } catch {
    return {};
  }
}

function parseRedirectProductPreview(location = '', sourceUrl = '') {
  const decodedLocation = decodeRepeated(location, 4);
  const parsed = parseProductUrlParams(decodedLocation);
  if (!parsed.name && !parsed.imageUrl) return {};
  return {
    ...parsed,
    sourceUrl: sourceUrl || decodedLocation,
    confidence: parsed.confidence || 'high'
  };
}

function readMeta(html, names = []) {
  for (const name of names) {
    const pattern = new RegExp(`<meta[^>]+(?:property|name)=["']${name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}["'][^>]*content=["']([^"']+)["'][^>]*>`, 'i');
    const match = html.match(pattern);
    if (match?.[1]) return decodeHtmlEntities(match[1]);
    const reversePattern = new RegExp(`<meta[^>]+content=["']([^"']+)["'][^>]*(?:property|name)=["']${name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}["'][^>]*>`, 'i');
    const reverseMatch = html.match(reversePattern);
    if (reverseMatch?.[1]) return decodeHtmlEntities(reverseMatch[1]);
  }
  return '';
}

function parseJsonLdProduct(html, pageUrl) {
  const scripts = html.match(/<script[^>]+type=["']application\/ld\+json["'][^>]*>[\s\S]*?<\/script>/gi) || [];
  for (const block of scripts.slice(0, 8)) {
    const raw = block.replace(/^<script[^>]*>/i, '').replace(/<\/script>$/i, '').trim();
    if (!raw) continue;
    try {
      const parsed = JSON.parse(decodeHtmlEntities(raw));
      const queue = Array.isArray(parsed) ? [...parsed] : [parsed];
      while (queue.length) {
        const item = queue.shift();
        if (!item || typeof item !== 'object') continue;
        const type = item['@type'];
        const types = Array.isArray(type) ? type : [type];
        if (types.some((value) => String(value).toLowerCase() === 'product')) {
          const image = Array.isArray(item.image) ? item.image[0] : item.image;
          const offer = Array.isArray(item.offers) ? item.offers[0] : item.offers;
          const brand = Array.isArray(item.brand) ? item.brand[0] : item.brand;
          return {
            name: decodeHtmlEntities(item.name || ''),
            subtitle: decodeHtmlEntities(item.description || ''),
            brandName: decodeHtmlEntities(typeof brand === 'string' ? brand : brand?.name || ''),
            brandLogoUrl: absolutizeUrl(typeof brand === 'object' ? brand?.logo || brand?.image || '' : '', pageUrl),
            introduction: decodeHtmlEntities(item.description || ''),
            imageUrl: absolutizeUrl(typeof image === 'string' ? image : image?.url || '', pageUrl),
            price: offer?.price || offer?.lowPrice || ''
          };
        }
        if (Array.isArray(item['@graph'])) queue.push(...item['@graph']);
      }
    } catch {
      // Ignore malformed structured data from commerce pages.
    }
  }
  return {};
}

function parseProductHtml(html, pageUrl) {
  const urlParams = parseProductUrlParams(pageUrl);
  const title = readMeta(html, ['og:title', 'twitter:title', 'title']) || decodeHtmlEntities((html.match(/<title[^>]*>([\s\S]*?)<\/title>/i) || [])[1] || '');
  const description = readMeta(html, ['og:description', 'twitter:description', 'description']);
  const image = readMeta(html, ['og:image', 'twitter:image', 'twitter:image:src', 'image']);
  const price = readMeta(html, ['product:price:amount', 'og:price:amount', 'price']);
  const brandLogo = readMeta(html, ['logo', 'og:logo']);
  const jsonLd = parseJsonLdProduct(html, pageUrl);
  const name = urlParams.name || jsonLd.name || title.replace(/\s*[-_|].{0,30}$/, '').trim();
  const brandName = (urlParams.brandName || jsonLd.brandName || inferBrandNameFromTitle(name)).slice(0, 120);
  const priceText = String(urlParams.price || jsonLd.price || price || '').trim();
  const subtitle = (urlParams.subtitle || jsonLd.subtitle || description).slice(0, 180);
  const brandLogoUrl = absolutizeUrl(urlParams.brandLogoUrl || jsonLd.brandLogoUrl || brandLogo, pageUrl)
    || inferBrandLogoUrl(brandName, name);
  return {
    sourceUrl: pageUrl,
    name: name.slice(0, 120),
    subtitle,
    brandName,
    brandLogoUrl,
    introduction: (urlParams.introduction || jsonLd.introduction || description || buildProductIntroduction({ name, brandName, subtitle, price: priceText })).slice(0, 2000),
    imageUrl: absolutizeUrl(urlParams.imageUrl || jsonLd.imageUrl || image, pageUrl),
    price: priceText,
    confidence: urlParams.name ? 'high' : name ? 'medium' : 'low'
  };
}

function cleanSouvenirPayload(body = {}) {
  const teamId = Number(body.teamId || body.team_id || 0);
  const name = String(body.name || '').trim();
  const imageUrl = String(body.imageUrl || body.image_url || '').trim();
  const quotaTotal = Math.max(0, Math.round(Number(body.quotaTotal ?? body.quota_total ?? 0)));
  const quotaLeftRaw = body.quotaLeft ?? body.quota_left;
  const quotaLeft = quotaLeftRaw === undefined || quotaLeftRaw === null || quotaLeftRaw === ''
    ? quotaTotal
    : Math.max(0, Math.round(Number(quotaLeftRaw || 0)));
  const description = String(body.description || '').trim();
  const status = String(body.status || 'active').trim();
  return {
    teamId: Number.isFinite(teamId) && teamId > 0 ? teamId : 0,
    name,
    imageUrl,
    quotaTotal,
    quotaLeft: Math.min(quotaLeft, quotaTotal),
    description,
    status: status === 'disabled' ? 'disabled' : 'active'
  };
}

function cleanAddressPayload(body = {}) {
  const receiverName = String(body.receiverName || body.receiver_name || '').trim();
  const phone = String(body.phone || '').trim();
  const province = String(body.province || '').trim();
  const city = String(body.city || '').trim();
  const district = String(body.district || '').trim();
  const detail = String(body.detail || '').trim();
  const poiName = String(body.poiName || body.poi_name || '').trim();
  const longitude = body.longitude === undefined || body.longitude === null || body.longitude === '' ? null : Number(body.longitude);
  const latitude = body.latitude === undefined || body.latitude === null || body.latitude === '' ? null : Number(body.latitude);
  const label = String(body.label || '家').trim().slice(0, 40) || '家';
  const isDefault = body.isDefault === true || body.is_default === true || Number(body.isDefault || body.is_default || 0) === 1;
  return { receiverName, phone, province, city, district, detail, poiName, longitude, latitude, label, isDefault };
}

function monthlyActiveProductsExpression(teamAlias = 't') {
  return `(SELECT COUNT(*) FROM products p WHERE p.current_team_id = ${teamAlias}.id AND p.status = 'active' AND p.is_featured = 1)`;
}

async function countTeamMonthlyActiveProducts(teamId, excludeProductId = 0) {
  const rows = await query(
    `SELECT COUNT(*) AS count
     FROM products
     WHERE current_team_id = ?
       AND status = 'active'
       AND is_featured = 1
       AND id <> ?`,
    [teamId, Number(excludeProductId || 0)]
  );
  return Number(rows[0]?.count || 0);
}

async function ensureProductFeaturedColumn() {
  const rows = await query(
    `SELECT COLUMN_NAME AS columnName
     FROM information_schema.COLUMNS
     WHERE TABLE_SCHEMA = DATABASE()
       AND TABLE_NAME = 'products'
       AND COLUMN_NAME IN ('is_featured', 'brand_name', 'brand_logo_url', 'introduction', 'source_url', 'certificate_style', 'certificate_avatar_enabled', 'certificate_captain_photo_id')`
  );
  const existing = new Set(rows.map((row) => row.columnName));
  if (!existing.has('is_featured')) {
    await query('ALTER TABLE products ADD COLUMN is_featured TINYINT(1) NOT NULL DEFAULT 1 AFTER status');
  }
  if (!existing.has('brand_name')) {
    await query('ALTER TABLE products ADD COLUMN brand_name VARCHAR(120) DEFAULT NULL AFTER subtitle');
  }
  if (!existing.has('brand_logo_url')) {
    await query('ALTER TABLE products ADD COLUMN brand_logo_url VARCHAR(500) DEFAULT NULL AFTER brand_name');
  }
  if (!existing.has('introduction')) {
    await query('ALTER TABLE products ADD COLUMN introduction TEXT DEFAULT NULL AFTER brand_logo_url');
  }
  if (!existing.has('source_url')) {
    await query('ALTER TABLE products ADD COLUMN source_url VARCHAR(800) DEFAULT NULL AFTER introduction');
  }
  if (!existing.has('certificate_style')) {
    await query("ALTER TABLE products ADD COLUMN certificate_style VARCHAR(40) NOT NULL DEFAULT 'gold-classic' AFTER source_url");
  }
  if (!existing.has('certificate_avatar_enabled')) {
    await query('ALTER TABLE products ADD COLUMN certificate_avatar_enabled TINYINT(1) NOT NULL DEFAULT 0 AFTER certificate_style');
  }
  if (!existing.has('certificate_captain_photo_id')) {
    await query('ALTER TABLE products ADD COLUMN certificate_captain_photo_id BIGINT DEFAULT NULL AFTER certificate_avatar_enabled');
  }
}

async function ensureMonthlyProductSlots(teamId, excludeProductId = 0) {
  const teamRows = await query('SELECT id, monthly_product_limit AS monthlyProductLimit FROM teams WHERE id = ? LIMIT 1', [teamId]);
  if (!teamRows[0]) {
    const error = new Error('TEAM_NOT_FOUND');
    error.status = 400;
    error.publicMessage = '绑定的小队不存在';
    throw error;
  }
  const monthlyProductLimit = Math.min(
    MONTHLY_PRODUCT_LIMIT_MAX,
    Math.max(1, Number(teamRows[0].monthlyProductLimit || MONTHLY_PRODUCT_LIMIT_DEFAULT))
  );
  const currentCount = await countTeamMonthlyActiveProducts(teamId, excludeProductId);
  if (currentCount >= monthlyProductLimit) {
    const error = new Error('TEAM_MONTHLY_PRODUCT_LIMIT_REACHED');
    error.status = 400;
    error.publicMessage = `该小队对外展示产品已达上限（${monthlyProductLimit}个）`;
    throw error;
  }
}

async function ensureCanUseCaptainPhoto(user, photoId) {
  if (!photoId) return null;
  await ensureCaptainPhotosTable();
  const rows = await query(
    'SELECT id FROM captain_photos WHERE id = ? AND user_id = ? AND status = "active" LIMIT 1',
    [photoId, user.id]
  );
  if (!rows[0]) {
    const error = new Error('CAPTAIN_PHOTO_NOT_FOUND');
    error.status = 400;
    error.publicMessage = '请选择自己的形象照';
    throw error;
  }
  return photoId;
}

async function deactivateOtherTeamSouvenirs(teamId, keepSouvenirId = 0) {
  await query(
    `UPDATE souvenirs
     SET status = 'disabled'
     WHERE team_id = ? AND id <> ? AND status = 'active'`,
    [teamId, keepSouvenirId]
  );
}

function validateAddressPayload(payload) {
  if (!payload.receiverName) return { error: 'ADDRESS_RECEIVER_REQUIRED', message: '请填写收件人' };
  if (!/^1\d{10}$/.test(payload.phone)) return { error: 'ADDRESS_PHONE_INVALID', message: '请填写正确手机号' };
  if (!payload.detail) return { error: 'ADDRESS_DETAIL_REQUIRED', message: '请填写详细地址' };
  return null;
}

const defaultRules = [
  { title: '可以加入多个小队', summary: '你可以同时加入多个熟悉的小队，贡献、证书和排名会按小队分别计算。' },
  { title: '同一产品只归属一个小队', summary: '产品进入活动后会绑定负责小队，避免重复录入和重复审核。' },
  { title: '真实反馈才计入贡献', summary: '文字体验、实拍图、购物截图会进入审核，通过后增加贡献值。' },
  { title: '纪念品按条件领取', summary: '完成真实反馈和上传实拍后，可申请小队纪念品并查看物流进度。' }
];

function cleanRulesPayload(value) {
  const source = Array.isArray(value) ? value : [];
  return source
    .map((item) => ({
      title: String(item?.title || '').trim().slice(0, 80),
      summary: String(item?.summary || '').trim().slice(0, 500)
    }))
    .filter((item) => item.title && item.summary)
    .slice(0, 12);
}

async function ensureUploadTables() {
  await query(`
    CREATE TABLE IF NOT EXISTS app_settings (
      setting_key VARCHAR(80) PRIMARY KEY,
      setting_value TEXT NOT NULL,
      updated_by BIGINT DEFAULT NULL,
      updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
  `);
  await query('ALTER TABLE app_settings MODIFY setting_value TEXT NOT NULL');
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
  await query(
    `INSERT INTO app_settings (setting_key, setting_value)
     VALUES ('app_rules', ?)
     ON DUPLICATE KEY UPDATE setting_value = setting_value`,
    [JSON.stringify(defaultRules)]
  );
}

async function ensureProductInteractionTables() {
  await query(`
    CREATE TABLE IF NOT EXISTS product_price_votes (
      id BIGINT PRIMARY KEY AUTO_INCREMENT,
      user_id BIGINT NOT NULL,
      product_id BIGINT NOT NULL,
      option_label VARCHAR(80) NOT NULL,
      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
      updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
      UNIQUE KEY uk_product_price_votes (user_id, product_id),
      INDEX idx_product_price_votes_product (product_id)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
  `);
}

function priceVoteOptions(product) {
  const bonusPool = Number(product?.bonus_pool || product?.bonusPool || 0);
  if (bonusPool >= 800) return ['69元内', '79元内', '99元内', '看直播优惠'];
  return ['49元内', '59元内', '69元内', '看直播优惠'];
}

async function buildProductInsights(productId, userId = 0) {
  await ensureProductInteractionTables();
  const products = await query('SELECT * FROM products WHERE id = ? LIMIT 1', [productId]);
  const product = products[0];
  if (!product) {
    const error = new Error('PRODUCT_NOT_FOUND');
    error.status = 404;
    throw error;
  }

  const options = priceVoteOptions(product);
  const [voteRows, myVoteRows, scoreRows] = await Promise.all([
    query(
      `SELECT option_label AS optionLabel, COUNT(*) AS votes
       FROM product_price_votes
       WHERE product_id = ?
       GROUP BY option_label`,
      [productId]
    ),
    userId
      ? query('SELECT option_label AS optionLabel FROM product_price_votes WHERE product_id = ? AND user_id = ? LIMIT 1', [productId, userId])
      : Promise.resolve([]),
    query(
      `SELECT ranked.userId, ranked.nickname, ranked.avatarUrl, ranked.score
       FROM (
         SELECT u.id AS userId, u.nickname, u.avatar_url AS avatarUrl,
                SUM(item.score) AS score
         FROM (
           SELECT f.user_id AS userId, 20 AS score
           FROM product_feedback f
           WHERE f.product_id = ? AND f.status = 'approved'
           UNION ALL
           SELECT p.user_id AS userId, 10 AS score
           FROM proof_uploads p
           WHERE p.product_id = ? AND p.status = 'approved'
         ) item
         JOIN users u ON u.id = item.userId
         GROUP BY u.id, u.nickname, u.avatar_url
       ) ranked
       ORDER BY ranked.score DESC, ranked.userId ASC`,
      [productId, productId]
    )
  ]);

  const voteMap = new Map(voteRows.map((row) => [row.optionLabel, Number(row.votes || 0)]));
  const rankedRows = scoreRows.map((row, index) => ({ ...row, ranking: index + 1 }));
  const leaderboard = rankedRows.slice(0, 5).map((row) => ({
    userId: row.userId,
    nickname: row.nickname,
    avatarUrl: row.avatarUrl,
    score: Number(row.score || 0),
    ranking: Number(row.ranking || 0)
  }));
  const myRank = userId
    ? rankedRows.find((row) => Number(row.userId) === Number(userId)) || null
    : null;

  return {
    priceVotes: options.map((option) => ({ option, votes: voteMap.get(option) || 0 })),
    myPriceVote: myVoteRows[0]?.optionLabel || '',
    leaderboard,
    myRank: myRank
      ? { ranking: Number(myRank.ranking || 0), score: Number(myRank.score || 0) }
      : { ranking: 0, score: 0 }
  };
}

async function buildProductLeaderboard(productId, userId = 0) {
  const products = await query(
    `SELECT id, name, subtitle, brand_name AS brandName, brand_logo_url AS brandLogoUrl,
            introduction, source_url AS sourceUrl, certificate_style AS certificateStyle,
            certificate_avatar_enabled AS certificateAvatarEnabled, certificate_captain_photo_id AS certificateCaptainPhotoId,
            image_url AS imageUrl, bonus_pool AS bonusPool,
            (SELECT COUNT(DISTINCT pp.user_id) FROM product_participants pp WHERE pp.product_id = products.id) AS participants,
            (SELECT COUNT(*) FROM product_participants pp WHERE pp.product_id = products.id AND pp.intent = 'want') AS wantCount,
            (SELECT COUNT(*) FROM product_feedback f WHERE f.product_id = products.id AND f.status = 'approved') AS feedbackCount
     FROM products
     WHERE id = ?
     LIMIT 1`,
    [productId]
  );
  const product = products[0];
  if (!product) {
    const error = new Error('PRODUCT_NOT_FOUND');
    error.status = 404;
    throw error;
  }

  const rows = await query(
    `SELECT ranked.userId, ranked.nickname, ranked.avatarUrl, ranked.score,
            ranked.approvedFeedbackCount, ranked.approvedProofCount
     FROM (
       SELECT u.id AS userId, u.nickname, u.avatar_url AS avatarUrl,
              SUM(item.score) AS score,
              SUM(item.feedbackCount) AS approvedFeedbackCount,
              SUM(item.proofCount) AS approvedProofCount
       FROM (
         SELECT f.user_id AS userId, 20 AS score, 1 AS feedbackCount, 0 AS proofCount
         FROM product_feedback f
         WHERE f.product_id = ? AND f.status = 'approved'
         UNION ALL
         SELECT p.user_id AS userId, 10 AS score, 0 AS feedbackCount, 1 AS proofCount
         FROM proof_uploads p
         WHERE p.product_id = ? AND p.status = 'approved'
       ) item
       JOIN users u ON u.id = item.userId
       GROUP BY u.id, u.nickname, u.avatar_url
     ) ranked
     ORDER BY ranked.score DESC, ranked.userId ASC
     LIMIT 100`,
    [productId, productId]
  );
  const leaderboard = rows.map((row, index) => ({
    userId: row.userId,
    nickname: row.nickname,
    avatarUrl: row.avatarUrl,
    score: Number(row.score || 0),
    ranking: index + 1,
    approvedFeedbackCount: Number(row.approvedFeedbackCount || 0),
    approvedProofCount: Number(row.approvedProofCount || 0)
  }));
  const myRank = userId ? leaderboard.find((row) => Number(row.userId) === Number(userId)) || null : null;
  return {
    product,
    leaderboard,
    myRank: myRank
      ? { ranking: myRank.ranking, score: myRank.score }
      : { ranking: 0, score: 0 }
  };
}

function clampImageQuality(value) {
  const quality = Math.round(Number(value || 50));
  return Math.min(100, Math.max(1, Number.isFinite(quality) ? quality : 50));
}

function readMultipartFile(req) {
  return new Promise((resolve, reject) => {
    let rejected = false;
    const rejectOnce = (error) => {
      if (rejected) return;
      rejected = true;
      reject(error);
    };
    const contentType = req.get('content-type') || '';
    const match = contentType.match(/boundary=([^;]+)/i);
    if (!match) {
      const error = new Error('MULTIPART_BOUNDARY_REQUIRED');
      error.status = 400;
      error.publicMessage = '上传格式不正确，请重新选择图片';
      rejectOnce(error);
      return;
    }
    const boundary = `--${match[1]}`;
    const chunks = [];
    let total = 0;
    let tooLargeError = null;
    req.on('data', (chunk) => {
      total += chunk.length;
      if (total > 10 * 1024 * 1024) {
        if (!tooLargeError) {
          tooLargeError = new Error('FILE_TOO_LARGE');
          tooLargeError.status = 413;
          tooLargeError.publicMessage = '图片过大，请压缩到 10MB 以内后再上传';
        }
        return;
      }
      chunks.push(chunk);
    });
    req.on('error', rejectOnce);
    req.on('end', () => {
      if (rejected) return;
      if (tooLargeError) {
        rejectOnce(tooLargeError);
        return;
      }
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
      error.publicMessage = '请先选择要上传的图片';
      rejectOnce(error);
    });
  });
}

async function assignTeamLeader(conn, teamId, leaderUserId) {
  const [oldLeaders] = await conn.execute(
    `SELECT DISTINCT user_id AS userId
     FROM (
       SELECT leader_user_id AS user_id FROM teams WHERE id = ? AND leader_user_id IS NOT NULL
       UNION
       SELECT user_id FROM team_members WHERE team_id = ? AND role = 'leader'
     ) old_leaders`,
    [teamId, teamId]
  );

  if (!leaderUserId) {
    await conn.execute('UPDATE teams SET leader_user_id = NULL WHERE id = ?', [teamId]);
    await conn.execute("UPDATE team_members SET role = 'member', pinned = 0 WHERE team_id = ? AND role = 'leader'", [teamId]);
    for (const oldLeader of oldLeaders) {
      await syncCaptainRoleAfterLeaderChange(conn, oldLeader.userId);
    }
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
    `UPDATE users
     SET role = CASE WHEN role = 'admin' THEN role ELSE 'captain' END,
         member_level_id = CASE WHEN role = 'admin' THEN member_level_id ELSE COALESCE(?, member_level_id) END
     WHERE id = ?`,
    [captainLevel?.id || null, leaderUserId]
  );
  await conn.execute("UPDATE team_members SET role = 'member', pinned = 0 WHERE team_id = ? AND user_id <> ? AND role = 'leader'", [teamId, leaderUserId]);
  await conn.execute(
    `INSERT INTO team_members (user_id, team_id, role, contribution, ranking, active_products, pinned)
     VALUES (?, ?, 'leader', 0, 0, 0, 1)
     ON DUPLICATE KEY UPDATE role = 'leader', pinned = 1, updated_at = CURRENT_TIMESTAMP`,
    [leaderUserId, teamId]
  );
  await conn.execute('UPDATE teams SET leader_user_id = ? WHERE id = ?', [leaderUserId, teamId]);
  for (const oldLeader of oldLeaders) {
    if (Number(oldLeader.userId) !== Number(leaderUserId)) {
      await syncCaptainRoleAfterLeaderChange(conn, oldLeader.userId);
    }
  }
  return user;
}

async function syncCaptainRoleAfterLeaderChange(conn, userId) {
  if (!userId) return;
  const [[user]] = await conn.execute(
    `SELECT u.id, u.role, COUNT(t.id) AS ledTeams
     FROM users u
     LEFT JOIN teams t ON t.leader_user_id = u.id
     WHERE u.id = ?
     GROUP BY u.id, u.role
     LIMIT 1`,
    [userId]
  );
  if (!user || user.role !== 'captain' || Number(user.ledTeams || 0) > 0) return;

  const [[bronzeLevel]] = await conn.execute('SELECT id FROM member_levels WHERE code = ? LIMIT 1', ['bronze']);
  await conn.execute(
    'UPDATE users SET role = ?, member_level_id = COALESCE(?, member_level_id) WHERE id = ?',
    ['member', bronzeLevel?.id || null, userId]
  );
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

app.get('/api/rules', asyncRoute(async (_req, res) => {
  await ensureUploadTables();
  const rows = await query('SELECT setting_value AS value FROM app_settings WHERE setting_key = ? LIMIT 1', ['app_rules']);
  let rules = defaultRules;
  try {
    const parsed = JSON.parse(rows[0]?.value || '[]');
    const cleaned = cleanRulesPayload(parsed);
    if (cleaned.length) rules = cleaned;
  } catch {
    rules = defaultRules;
  }
  ok(res, rules);
}));

app.get('/api/admin/rules', asyncRoute(async (req, res) => {
  await requireAuth(req, ['admin']);
  await ensureUploadTables();
  const rows = await query('SELECT setting_value AS value, updated_at AS updatedAt FROM app_settings WHERE setting_key = ? LIMIT 1', ['app_rules']);
  let rules = defaultRules;
  try {
    const parsed = JSON.parse(rows[0]?.value || '[]');
    const cleaned = cleanRulesPayload(parsed);
    if (cleaned.length) rules = cleaned;
  } catch {
    rules = defaultRules;
  }
  ok(res, { rules, updatedAt: rows[0]?.updatedAt || null });
}));

app.patch('/api/admin/rules', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['admin']);
  await ensureUploadTables();
  const rules = cleanRulesPayload(req.body.rules);
  if (!rules.length) {
    return res.status(400).json({ ok: false, error: 'RULES_REQUIRED', message: '至少保留一条完整规则' });
  }
  await query(
    `INSERT INTO app_settings (setting_key, setting_value, updated_by)
     VALUES ('app_rules', ?, ?)
     ON DUPLICATE KEY UPDATE setting_value = VALUES(setting_value), updated_by = VALUES(updated_by)`,
    [JSON.stringify(rules), user.id]
  );
  ok(res, { rules });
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
  const phone = requestUsername(req.body);
  const password = String(req.body.password || '');
  const nickname = String(req.body.nickname || '').trim() || `看中会员${phone.slice(-4)}`;
  const inviteCode = String(req.body.inviteCode || '').trim().toUpperCase();

  if (!isValidUsername(phone)) return res.status(400).json({ ok: false, error: 'USERNAME_INVALID' });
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
  if (exists[0]) return res.status(409).json({ ok: false, error: 'USERNAME_EXISTS' });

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
  const phone = requestUsername(req.body);
  const password = String(req.body.password || '');
  if (!isValidUsername(phone) || !password) {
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
  const phone = requestUsername(req.body);
  const password = String(req.body.password || '');
  const nickname = String(req.body.nickname || '').trim() || `看中会员${phone.slice(-4)}`;
  const inviteCode = String(req.body.inviteCode || '').trim().toUpperCase();

  if (!isValidUsername(phone)) return res.status(400).json({ ok: false, error: 'USERNAME_INVALID' });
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

app.patch('/api/auth/me', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  const nickname = String(req.body.nickname ?? user.nickname ?? '').trim();
  const avatarUrl = String(req.body.avatarUrl ?? user.avatarUrl ?? '').trim();
  if (nickname.length < 2 || nickname.length > 24) {
    return res.status(400).json({ ok: false, error: 'NICKNAME_INVALID', message: '昵称需为 2-24 个字符' });
  }
  if (avatarUrl && !/^https?:\/\//.test(avatarUrl) && !avatarUrl.startsWith('/')) {
    return res.status(400).json({ ok: false, error: 'AVATAR_URL_INVALID', message: '头像地址不正确' });
  }
  await query(
    'UPDATE users SET nickname = ?, avatar_url = ? WHERE id = ?',
    [nickname, avatarUrl || null, user.id]
  );
  ok(res, await loadUser(user.id));
}));

app.get('/api/auth/me/summary', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  await ensureCertificateProfileColumns();
  await ensureCaptainPhotosTable();
  const [teams, certificates, claims] = await Promise.all([
    query(`
      SELECT t.id, t.name, t.avatar_url AS avatarUrl, t.slogan, t.leader_user_id AS leaderUserId, t.bonus_pool AS bonusPool,
             t.monthly_product_limit AS monthlyProductLimit,
             (SELECT COUNT(*) FROM team_members all_tm WHERE all_tm.team_id = t.id) AS memberCount,
             t.active_count AS activeCount, t.ranking, tm.role, tm.contribution,
             ${monthlyActiveProductsExpression('t')} AS activeProducts,
             tm.active_products AS memberActiveProducts, tm.pinned, 1 AS joined
      FROM team_members tm
      JOIN teams t ON t.id = tm.team_id
      WHERE tm.user_id = ?
      ORDER BY tm.pinned DESC, tm.contribution DESC, t.bonus_pool DESC, t.id ASC
    `, [user.id]),
    query(`SELECT c.id, c.title, c.description, c.progress, c.required_count AS requiredCount,
                  c.status, c.issued_at AS issuedAt, c.source_product_id AS sourceProductId,
                  c.certificate_no AS certificateNo, c.version, c.recipient_name AS recipientName,
                  c.award_title AS awardTitle, c.category_text AS categoryText,
                  c.source_type AS sourceType, c.source_id AS sourceId,
                  c.certificate_style AS certificateStyle, c.certificate_avatar_enabled AS certificateAvatarEnabled,
                  c.personal_photo_url AS personalPhotoUrl, ${certificateCaptainPhotoSql('p', 't')} AS captainPhotoUrl,
                  t.name AS teamName, p.name AS productName
           FROM certificates c
           LEFT JOIN teams t ON t.id = c.team_id
           LEFT JOIN products p ON p.id = c.source_product_id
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

app.get('/api/auth/me/records', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  await ensureProofReviewColumns();
  await ensureRecommendationProductColumn();
  const [feedback, proofUploads, recommendations, souvenirClaims] = await Promise.all([
    query(`
      SELECT f.id, f.product_id AS productId, p.name AS productName, p.current_team_id AS teamId,
             t.name AS teamName, f.duration, f.likes, f.dislikes, f.status,
             f.image_urls AS imageUrls, f.proof_urls AS proofUrls,
             f.review_note AS reviewNote, f.created_at AS createdAt, f.reviewed_at AS reviewedAt
      FROM product_feedback f
      JOIN products p ON p.id = f.product_id
      LEFT JOIN teams t ON t.id = p.current_team_id
      WHERE f.user_id = ?
      ORDER BY f.created_at DESC, f.id DESC
      LIMIT 80
    `, [user.id]),
    query(`
      SELECT u.id, u.product_id AS productId, p.name AS productName, p.current_team_id AS teamId,
             t.name AS teamName, u.kind, u.image_urls AS imageUrls, u.note, u.status,
             u.review_note AS reviewNote, u.created_at AS createdAt, u.updated_at AS updatedAt,
             u.reviewed_at AS reviewedAt
      FROM proof_uploads u
      LEFT JOIN products p ON p.id = u.product_id
      LEFT JOIN teams t ON t.id = p.current_team_id
      WHERE u.user_id = ?
      ORDER BY u.created_at DESC, u.id DESC
      LIMIT 80
    `, [user.id]),
    query(`
      SELECT r.id, r.team_id AS teamId, t.name AS teamName, r.name, r.category,
             r.image_urls AS imageUrls,
             r.channel, r.reference_price AS referencePrice, r.reason,
             r.relation_text AS relation, r.status, r.review_note AS reviewNote,
             r.created_product_id AS createdProductId,
             r.created_at AS createdAt, r.reviewed_at AS reviewedAt
      FROM product_recommendations r
      LEFT JOIN teams t ON t.id = r.team_id
      WHERE r.user_id = ?
      ORDER BY r.created_at DESC, r.id DESC
      LIMIT 80
    `, [user.id]),
    query(`
      SELECT c.id, c.status, c.created_at AS createdAt, c.updated_at AS updatedAt,
             s.id AS souvenirId, s.name AS souvenirName, s.team_id AS teamId,
             t.name AS teamName, a.receiver_name AS receiverName, a.phone AS receiverPhone,
             a.province, a.city, a.district, a.detail
      FROM souvenir_claims c
      JOIN souvenirs s ON s.id = c.souvenir_id
      JOIN teams t ON t.id = s.team_id
      JOIN addresses a ON a.id = c.address_id
      WHERE c.user_id = ?
      ORDER BY c.created_at DESC, c.id DESC
      LIMIT 80
    `, [user.id])
  ]);

  ok(res, { feedback, proofUploads, recommendations, souvenirClaims });
}));

app.post('/api/auth/logout', asyncRoute(async (req, res) => {
  const header = req.get('authorization') || '';
  const token = header.replace(/^Bearer\s+/i, '').trim();
  if (token) await query('DELETE FROM auth_sessions WHERE token_hash = ?', [tokenHash(token)]);
  ok(res, { loggedOut: true });
}));

app.get('/api/admin/invite-codes', asyncRoute(async (req, res) => {
  await requireAuth(req, ['admin']);
  const limit = readLimit(req.query.limit, 100, 200);
  const rows = await query(
    `SELECT c.id, c.code, c.role, c.member_level_id AS memberLevelId, l.name AS levelName,
            c.team_id AS teamId, t.name AS teamName, c.max_uses AS maxUses, c.used_count AS usedCount,
            c.status, c.expires_at AS expiresAt, c.note, c.created_at AS createdAt
     FROM invite_codes c
     LEFT JOIN member_levels l ON l.id = c.member_level_id
     LEFT JOIN teams t ON t.id = c.team_id
     ORDER BY c.created_at DESC, c.id DESC
     LIMIT ?`,
    [limit]
  );
  ok(res, rows);
}));

app.post('/api/admin/invite-codes', asyncRoute(async (req, res) => {
  const admin = await requireAuth(req, ['admin']);
  const role = ['admin', 'captain', 'member'].includes(req.body.role) ? req.body.role : 'member';
  const code = String(req.body.code || crypto.randomBytes(5).toString('hex')).trim().toUpperCase();
  const exists = await query('SELECT id FROM invite_codes WHERE code = ? LIMIT 1', [code]);
  if (exists[0]) {
    return res.status(409).json({ ok: false, error: 'INVITE_CODE_EXISTS', message: '邀请码已存在，请换一个' });
  }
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

app.patch('/api/admin/invite-codes/:id/status', asyncRoute(async (req, res) => {
  await requireAuth(req, ['admin']);
  const id = Number(req.params.id);
  const status = String(req.body.status || '').trim();
  if (!['active', 'disabled'].includes(status)) {
    return res.status(400).json({ ok: false, error: 'INVITE_STATUS_INVALID', message: '邀请码状态不正确' });
  }
  const result = await query('UPDATE invite_codes SET status = ? WHERE id = ?', [status, id]);
  if (result.affectedRows === 0) {
    return res.status(404).json({ ok: false, error: 'INVITE_CODE_NOT_FOUND', message: '邀请码不存在' });
  }
  const rows = await query(
    `SELECT c.id, c.code, c.role, c.member_level_id AS memberLevelId, l.name AS levelName,
            c.team_id AS teamId, t.name AS teamName, c.max_uses AS maxUses, c.used_count AS usedCount,
            c.status, c.expires_at AS expiresAt, c.note, c.created_at AS createdAt
     FROM invite_codes c
     LEFT JOIN member_levels l ON l.id = c.member_level_id
     LEFT JOIN teams t ON t.id = c.team_id
     WHERE c.id = ?
     LIMIT 1`,
    [id]
  );
  ok(res, rows[0]);
}));

app.get('/api/admin/teams', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['admin', 'captain']);
  const keyword = String(req.query.keyword || '').trim();
  const where = ['1 = 1'];
  const params = [];
  if (user.role === 'captain') {
    where.push('t.leader_user_id = ?');
    params.push(user.id);
  }
  if (keyword) {
    where.push('(t.name LIKE ? OR t.slogan LIKE ? OR u.nickname LIKE ? OR u.phone LIKE ?)');
    params.push(`%${keyword}%`, `%${keyword}%`, `%${keyword}%`, `%${keyword}%`);
  }
  const rows = await query(
    `SELECT t.id, t.name, t.avatar_url AS avatarUrl, t.slogan, t.leader_user_id AS leaderUserId,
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

app.get('/api/admin/teams/:id', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['admin', 'captain']);
  const teamId = Number(req.params.id);
  const params = [teamId];
  const where = ['t.id = ?'];
  if (user.role === 'captain') {
    where.push('t.leader_user_id = ?');
    params.push(user.id);
  }
  const rows = await query(
    `SELECT t.id, t.name, t.avatar_url AS avatarUrl, t.slogan, t.leader_user_id AS leaderUserId,
            u.nickname AS leaderNickname, u.phone AS leaderPhone,
            t.bonus_pool AS bonusPool, t.monthly_product_limit AS monthlyProductLimit,
            COUNT(tm.user_id) AS memberCount, t.active_count AS activeCount, t.ranking,
            t.is_pinned AS isPinned, COUNT(tm.user_id) AS realMemberCount,
            t.created_at AS createdAt, t.updated_at AS updatedAt
     FROM teams t
     LEFT JOIN users u ON u.id = t.leader_user_id
     LEFT JOIN team_members tm ON tm.team_id = t.id
     WHERE ${where.join(' AND ')}
     GROUP BY t.id, u.id
     LIMIT 1`,
    params
  );
  if (!rows[0]) return res.status(404).json({ ok: false, error: 'TEAM_NOT_FOUND', message: '小队不存在' });
  ok(res, rows[0]);
}));

app.post('/api/admin/teams', asyncRoute(async (req, res) => {
  await requireAuth(req, ['admin']);
  const payload = cleanTeamPayload(req.body);
  if (!payload.name) return res.status(400).json({ ok: false, error: 'TEAM_NAME_REQUIRED' });

  const conn = await pool.getConnection();
  try {
    await conn.beginTransaction();
    const [result] = await conn.execute(
      `INSERT INTO teams (name, avatar_url, slogan, bonus_pool, monthly_product_limit, member_count, active_count, ranking, is_pinned)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
      [
        payload.name,
        payload.avatarUrl || null,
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
       SET name = ?, avatar_url = ?, slogan = ?, bonus_pool = ?, monthly_product_limit = ?,
           is_pinned = ?
       WHERE id = ?`,
      [
        payload.name,
        payload.avatarUrl || null,
        payload.slogan || null,
        payload.bonusPool,
        payload.monthlyProductLimit,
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

  const relatedRows = await query(
    `SELECT
       (SELECT COUNT(*) FROM team_members WHERE team_id = ?) AS memberCount,
       (SELECT COUNT(*) FROM products WHERE current_team_id = ?) AS productCount,
       (SELECT COUNT(*) FROM souvenirs WHERE team_id = ?) AS souvenirCount,
       (SELECT COUNT(*) FROM invite_codes WHERE team_id = ?) AS inviteCount,
       (SELECT COUNT(*) FROM product_recommendations WHERE team_id = ?) AS recommendationCount,
       (SELECT COUNT(*) FROM certificates WHERE team_id = ?) AS certificateCount`,
    [teamId, teamId, teamId, teamId, teamId, teamId]
  );
  const related = relatedRows[0] || {};
  const relatedTotal = ['memberCount', 'productCount', 'souvenirCount', 'inviteCount', 'recommendationCount', 'certificateCount']
    .reduce((sum, key) => sum + Number(related[key] || 0), 0);
  if (relatedTotal > 0) {
    return res.status(400).json({
      ok: false,
      error: 'TEAM_HAS_RELATED_DATA',
      message: '该小队已有成员、产品或业务记录，不能直接删除',
      data: related
    });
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

  const ledRows = await query('SELECT COUNT(*) AS ledTeams FROM teams WHERE leader_user_id = ?', [userId]);
  if (Number(ledRows[0]?.ledTeams || 0) > 0 && (status !== 'active' || !['captain', 'admin'].includes(role))) {
    return res.status(400).json({
      ok: false,
      error: 'TEAM_LEADER_ROLE_REQUIRED',
      message: '该用户仍在管理小队，不能改成普通成员或禁用'
    });
  }

  await query(
    'UPDATE users SET role = ?, member_level_id = ?, status = ? WHERE id = ?',
    [role, levels[0].id, status, userId]
  );
  ok(res, await loadUser(userId));
}));

app.get('/api/admin/products', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['admin', 'captain']);
  await ensureProductFeaturedColumn();
  const where = ['1 = 1'];
  const keyword = String(req.query.keyword || '').trim();
  const params = [];
  if (user.role === 'captain') {
    where.push('p.current_team_id IN (SELECT id FROM teams WHERE leader_user_id = ?)');
    params.push(user.id);
  }
  if (keyword) {
    where.push('(p.name LIKE ? OR p.subtitle LIKE ? OR t.name LIKE ?)');
    params.push(`%${keyword}%`, `%${keyword}%`, `%${keyword}%`);
  }
  const rows = await query(
    `SELECT p.id, p.name, p.subtitle, p.brand_name AS brandName, p.brand_logo_url AS brandLogoUrl,
            p.introduction, p.source_url AS sourceUrl, p.certificate_style AS certificateStyle,
            p.certificate_avatar_enabled AS certificateAvatarEnabled, p.certificate_captain_photo_id AS certificateCaptainPhotoId,
            ${certificateCaptainPhotoSql('p', 't')} AS certificateCaptainPhotoUrl,
            p.image_url AS imageUrl, p.status, p.is_featured AS isFeatured,
            p.bonus_pool AS bonusPool, p.current_team_id AS currentTeamId, t.name AS teamName, t.avatar_url AS teamAvatarUrl,
            (SELECT COUNT(DISTINCT pp.user_id) FROM product_participants pp WHERE pp.product_id = p.id) AS participants,
            (SELECT COUNT(*) FROM product_participants pp WHERE pp.product_id = p.id AND pp.intent = 'want') AS wantCount,
            (SELECT COUNT(*) FROM product_feedback f WHERE f.product_id = p.id AND f.status = 'approved') AS feedbackCount,
      p.created_at AS createdAt, p.updated_at AS updatedAt
     FROM products p
     LEFT JOIN teams t ON t.id = p.current_team_id
     WHERE ${where.join(' AND ')}
     ORDER BY p.id DESC
     LIMIT 200`,
    params
  );
  ok(res, rows);
}));

app.post('/api/admin/products/preview', asyncRoute(async (req, res) => {
  await requireAuth(req, ['admin', 'captain']);
  const source = String(req.body?.source || req.body?.url || '').trim();
  const detectedUrl = extractProductUrl(source);
  if (!detectedUrl) {
    return res.status(400).json({ ok: false, error: 'PRODUCT_URL_REQUIRED', message: '请粘贴产品链接或带链接的口令' });
  }
  if (!isSafeExternalProductUrl(detectedUrl)) {
    return res.status(400).json({ ok: false, error: 'PRODUCT_URL_INVALID', message: '暂不支持该产品链接' });
  }
  const textPreview = parseSharedProductText(source, detectedUrl);

  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), 8000);
  try {
    const redirectResponse = await fetch(detectedUrl, {
      redirect: 'manual',
      signal: controller.signal,
      headers: {
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        referer: 'https://www.douyin.com/',
        accept: 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'accept-language': 'zh-CN,zh;q=0.9,en;q=0.6'
      }
    });
    const redirectLocation = redirectResponse.headers.get('location');
    if (redirectLocation) {
      const resolvedLocation = absolutizeUrl(redirectLocation, detectedUrl);
      const redirectPreview = parseRedirectProductPreview(resolvedLocation, detectedUrl);
      if (redirectPreview.name || redirectPreview.imageUrl) {
        const brandLogoUrl = redirectPreview.brandLogoUrl
          || textPreview.brandLogoUrl
          || await searchBrandLogoUrl(redirectPreview.brandName || textPreview.brandName, redirectPreview.name || textPreview.name);
        return ok(res, {
          ...textPreview,
          ...redirectPreview,
          name: redirectPreview.name || textPreview.name,
          subtitle: redirectPreview.subtitle || textPreview.subtitle,
          brandName: redirectPreview.brandName || textPreview.brandName,
          brandLogoUrl,
          introduction: redirectPreview.introduction || textPreview.introduction,
          sourceUrl: redirectPreview.sourceUrl || textPreview.sourceUrl,
          imageUrl: redirectPreview.imageUrl || textPreview.imageUrl,
          price: redirectPreview.price || textPreview.price,
          confidence: 'high'
        });
      }
    }
    const response = await fetch(detectedUrl, {
      redirect: 'follow',
      signal: controller.signal,
      headers: {
        'user-agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0 ProductPreview',
        accept: 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'accept-language': 'zh-CN,zh;q=0.9,en;q=0.6'
      }
    });
    const contentType = response.headers.get('content-type') || '';
    if (!response.ok || !contentType.includes('text/html')) {
      if (textPreview.name) return ok(res, textPreview);
      return res.status(400).json({ ok: false, error: 'PRODUCT_PREVIEW_UNAVAILABLE', message: '暂时无法读取该产品链接，请手动填写' });
    }
    const html = await response.text();
    const pagePreview = parseProductHtml(html.slice(0, 800000), response.url || detectedUrl);
    const preview = {
      ...textPreview,
      ...pagePreview,
      name: pagePreview.name || textPreview.name,
      subtitle: pagePreview.subtitle || textPreview.subtitle,
      brandName: pagePreview.brandName || textPreview.brandName,
      brandLogoUrl: pagePreview.brandLogoUrl || textPreview.brandLogoUrl,
      introduction: pagePreview.introduction || textPreview.introduction,
      sourceUrl: pagePreview.sourceUrl || textPreview.sourceUrl,
      imageUrl: pagePreview.imageUrl || textPreview.imageUrl,
      price: pagePreview.price || textPreview.price,
      confidence: pagePreview.name ? pagePreview.confidence : textPreview.confidence
    };
    if (!preview.brandLogoUrl) {
      preview.brandLogoUrl = await searchBrandLogoUrl(preview.brandName, preview.name);
    }
    if (!preview.name && !preview.imageUrl && !preview.subtitle) {
      return res.status(400).json({ ok: false, error: 'PRODUCT_PREVIEW_EMPTY', message: '没有识别到产品信息，请手动填写' });
    }
    ok(res, preview);
  } catch (error) {
    if (textPreview.name) return ok(res, textPreview);
    const message = error?.name === 'AbortError' ? '产品链接读取超时，请稍后重试' : '产品链接读取失败，请手动填写';
    res.status(400).json({ ok: false, error: 'PRODUCT_PREVIEW_FAILED', message });
  } finally {
    clearTimeout(timer);
  }
}));

app.post('/api/admin/products', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['admin', 'captain']);
  await ensureProductFeaturedColumn();
  const payload = cleanProductPayload(req.body);
  if (!payload.name) return res.status(400).json({ ok: false, error: 'PRODUCT_NAME_REQUIRED', message: '请输入产品名称' });
  if (payload.status === 'active' && !payload.currentTeamId) {
    return res.status(400).json({ ok: false, error: 'TEAM_REQUIRED', message: '对外展示产品请先选择绑定小队' });
  }
  if (payload.currentTeamId) {
    const teams = await query('SELECT id FROM teams WHERE id = ? LIMIT 1', [payload.currentTeamId]);
    if (!teams[0]) return res.status(400).json({ ok: false, error: 'TEAM_NOT_FOUND', message: '绑定的小队不存在' });
    if (user.role === 'captain') {
      await ensureCanManageTeam(user, payload.currentTeamId);
    }
  } else if (user.role === 'captain') {
    return res.status(400).json({ ok: false, error: 'TEAM_REQUIRED', message: '请绑定队长所管理的小队' });
  }
  const isFeatured = payload.hasFeaturedKey ? payload.isFeatured : true;
  if (payload.status === 'active' && isFeatured && payload.currentTeamId) {
    await ensureMonthlyProductSlots(payload.currentTeamId);
  }
  await ensureCanUseCaptainPhoto(user, payload.certificateCaptainPhotoId);
  const result = await query(
    `INSERT INTO products (name, subtitle, brand_name, brand_logo_url, introduction, source_url, certificate_style, certificate_avatar_enabled, certificate_captain_photo_id, image_url, status, is_featured, bonus_pool, participants, want_count, feedback_count, current_team_id)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 0, 0, 0, ?)`,
    [
      payload.name,
      payload.subtitle || null,
      payload.brandName || null,
      payload.brandLogoUrl || null,
      payload.introduction || null,
      payload.sourceUrl || null,
      payload.certificateStyle,
      payload.certificateAvatarEnabled ? 1 : 0,
      payload.certificateCaptainPhotoId || null,
      payload.imageUrl || null,
      payload.status,
      isFeatured ? 1 : 0,
      payload.bonusPool,
      payload.currentTeamId
    ]
  );
  const rows = await query(
    `SELECT p.id, p.name, p.subtitle, p.brand_name AS brandName, p.brand_logo_url AS brandLogoUrl,
            p.introduction, p.source_url AS sourceUrl, p.certificate_style AS certificateStyle,
            p.certificate_avatar_enabled AS certificateAvatarEnabled, p.certificate_captain_photo_id AS certificateCaptainPhotoId,
            ${certificateCaptainPhotoSql('p', 't')} AS certificateCaptainPhotoUrl,
            p.image_url AS imageUrl, p.status, p.is_featured AS isFeatured,
            p.bonus_pool AS bonusPool, p.current_team_id AS currentTeamId, t.name AS teamName, t.avatar_url AS teamAvatarUrl,
            0 AS participants, 0 AS wantCount, 0 AS feedbackCount
     FROM products p
     LEFT JOIN teams t ON t.id = p.current_team_id
     WHERE p.id = ?
     LIMIT 1`,
    [result.insertId]
  );
  ok(res, rows[0]);
}));

app.patch('/api/admin/products/:id', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['admin', 'captain']);
  await ensureProductFeaturedColumn();
  const productId = Number(req.params.id);
  const currentRows = await query(
    'SELECT id, current_team_id AS currentTeamId, status, is_featured AS isFeatured FROM products WHERE id = ? LIMIT 1',
    [productId]
  );
  if (!currentRows[0]) return res.status(404).json({ ok: false, error: 'PRODUCT_NOT_FOUND', message: '产品不存在' });

  const payload = cleanProductPayload(req.body);
  const hasTeamInput = Object.prototype.hasOwnProperty.call(req.body, 'currentTeamId') || Object.prototype.hasOwnProperty.call(req.body, 'current_team_id');
  const nextTeamId = hasTeamInput ? Number(payload.currentTeamId || 0) : Number(currentRows[0].currentTeamId || 0);
  if (!payload.name) return res.status(400).json({ ok: false, error: 'PRODUCT_NAME_REQUIRED', message: '请输入产品名称' });
  const nextStatus = payload.status || currentRows[0].status;
  if (nextStatus === 'active' && !nextTeamId) {
    return res.status(400).json({ ok: false, error: 'TEAM_REQUIRED', message: '对外展示产品请先选择绑定小队' });
  }
  if (nextTeamId) {
    if (user.role === 'captain') {
      await ensureCanManageTeam(user, nextTeamId);
    }
    const teams = await query('SELECT id FROM teams WHERE id = ? LIMIT 1', [nextTeamId]);
    if (!teams[0]) return res.status(400).json({ ok: false, error: 'TEAM_NOT_FOUND', message: '绑定的小队不存在' });
  } else if (user.role === 'captain' && currentRows[0].currentTeamId) {
    await ensureCanManageTeam(user, currentRows[0].currentTeamId);
  } else if (user.role === 'captain') {
    return res.status(400).json({ ok: false, error: 'TEAM_REQUIRED', message: '请绑定队长所管理的小队' });
  }
  const nextIsFeatured = payload.hasFeaturedKey ? payload.isFeatured : Number(currentRows[0].isFeatured) === 1;
  if (nextStatus === 'active' && nextIsFeatured) {
    await ensureMonthlyProductSlots(nextTeamId, productId);
  }
  await ensureCanUseCaptainPhoto(user, payload.certificateCaptainPhotoId);
  const result = await query(
    `UPDATE products
     SET name = ?, subtitle = ?, brand_name = ?, brand_logo_url = ?, introduction = ?, source_url = ?,
         certificate_style = ?, certificate_avatar_enabled = ?, certificate_captain_photo_id = ?,
         image_url = ?, status = ?, is_featured = ?, bonus_pool = ?, current_team_id = ?
     WHERE id = ?`,
    [
      payload.name,
      payload.subtitle || null,
      payload.brandName || null,
      payload.brandLogoUrl || null,
      payload.introduction || null,
      payload.sourceUrl || null,
      payload.certificateStyle,
      payload.certificateAvatarEnabled ? 1 : 0,
      payload.certificateCaptainPhotoId || null,
      payload.imageUrl || null,
      payload.status,
      nextIsFeatured ? 1 : 0,
      payload.bonusPool,
      nextTeamId,
      productId
    ]
  );
  await refreshProductCounters(productId);
  const rows = await query(
    `SELECT p.id, p.name, p.subtitle, p.brand_name AS brandName, p.brand_logo_url AS brandLogoUrl,
            p.introduction, p.source_url AS sourceUrl, p.certificate_style AS certificateStyle,
            p.certificate_avatar_enabled AS certificateAvatarEnabled, p.certificate_captain_photo_id AS certificateCaptainPhotoId,
            ${certificateCaptainPhotoSql('p', 't')} AS certificateCaptainPhotoUrl,
            p.image_url AS imageUrl, p.status, p.is_featured AS isFeatured,
            p.bonus_pool AS bonusPool, p.current_team_id AS currentTeamId, t.name AS teamName, t.avatar_url AS teamAvatarUrl,
            (SELECT COUNT(DISTINCT pp.user_id) FROM product_participants pp WHERE pp.product_id = p.id) AS participants,
            (SELECT COUNT(*) FROM product_participants pp WHERE pp.product_id = p.id AND pp.intent = 'want') AS wantCount,
            (SELECT COUNT(*) FROM product_feedback f WHERE f.product_id = p.id AND f.status = 'approved') AS feedbackCount
     FROM products p
     LEFT JOIN teams t ON t.id = p.current_team_id
     WHERE p.id = ?
     LIMIT 1`,
    [productId]
  );
  ok(res, rows[0]);
}));

app.delete('/api/admin/products/:id', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['admin', 'captain']);
  await ensureProductInteractionTables();
  const productId = Number(req.params.id);
  if (!Number.isFinite(productId) || productId <= 0) {
    return res.status(400).json({ ok: false, error: 'PRODUCT_ID_INVALID' });
  }
  const currentRows = await query('SELECT current_team_id AS currentTeamId FROM products WHERE id = ? LIMIT 1', [productId]);
  if (!currentRows[0]) return res.status(404).json({ ok: false, error: 'PRODUCT_NOT_FOUND' });
  if (currentRows[0].currentTeamId) {
    await ensureCanManageTeam(user, currentRows[0].currentTeamId);
  } else if (user.role === 'captain') {
    return res.status(400).json({ ok: false, error: 'TEAM_REQUIRED', message: '该产品未绑定小队，无法由队长管理' });
  }
  const relatedRows = await query(
    `SELECT
       (SELECT COUNT(*) FROM product_participants WHERE product_id = ?) AS participantCount,
       (SELECT COUNT(*) FROM product_feedback WHERE product_id = ?) AS feedbackCount,
       (SELECT COUNT(*) FROM proof_uploads WHERE product_id = ?) AS proofCount,
       (SELECT COUNT(*) FROM product_price_votes WHERE product_id = ?) AS voteCount`,
    [productId, productId, productId, productId]
  );
  const related = relatedRows[0] || {};
  const relatedTotal = ['participantCount', 'feedbackCount', 'proofCount', 'voteCount']
    .reduce((sum, key) => sum + Number(related[key] || 0), 0);
  if (relatedTotal > 0) {
    return res.status(400).json({
      ok: false,
      error: 'PRODUCT_HAS_RELATED_DATA',
      message: '该产品已有参与、反馈或上传记录，不能直接删除',
      data: related
    });
  }
  const result = await query('DELETE FROM products WHERE id = ?', [productId]);
  if (result.affectedRows === 0) return res.status(404).json({ ok: false, error: 'PRODUCT_NOT_FOUND' });
  ok(res, { deleted: true, productId });
}));

app.get('/api/admin/souvenirs', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['admin', 'captain']);
  await ensureSouvenirStatusColumn();
  const keyword = String(req.query.keyword || '').trim();
  const where = ['1 = 1'];
  const params = [];
  if (user.role === 'captain') {
    where.push('s.team_id IN (SELECT id FROM teams WHERE leader_user_id = ?)');
    params.push(user.id);
  }
  if (keyword) {
    where.push('(s.name LIKE ? OR s.description LIKE ? OR t.name LIKE ?)');
    params.push(`%${keyword}%`, `%${keyword}%`, `%${keyword}%`);
  }
  const rows = await query(
    `SELECT s.id, s.team_id AS teamId, t.name AS teamName, s.name, s.image_url AS imageUrl,
            s.quota_total AS quotaTotal, s.quota_left AS quotaLeft, s.description,
     s.status,
            (SELECT COUNT(*) FROM souvenir_claims c WHERE c.souvenir_id = s.id) AS claimCount,
            s.created_at AS createdAt, s.updated_at AS updatedAt
     FROM souvenirs s
     JOIN teams t ON t.id = s.team_id
     WHERE ${where.join(' AND ')}
     ORDER BY s.id DESC
     LIMIT 200`,
    params
  );
  ok(res, rows);
}));

app.post('/api/admin/souvenirs', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['admin', 'captain']);
  await ensureSouvenirStatusColumn();
  const payload = cleanSouvenirPayload(req.body);
  if (!payload.teamId) return res.status(400).json({ ok: false, error: 'TEAM_REQUIRED', message: '请选择绑定小队' });
  if (!payload.name) return res.status(400).json({ ok: false, error: 'SOUVENIR_NAME_REQUIRED', message: '请输入纪念品名称' });
  const teams = await query('SELECT id FROM teams WHERE id = ? LIMIT 1', [payload.teamId]);
  if (!teams[0]) return res.status(400).json({ ok: false, error: 'TEAM_NOT_FOUND', message: '绑定的小队不存在' });
  if (user.role === 'captain') {
    await ensureCanManageTeam(user, payload.teamId);
  }
  const result = await query(
    `INSERT INTO souvenirs (team_id, name, image_url, quota_total, quota_left, description, status)
     VALUES (?, ?, ?, ?, ?, ?, ?)`,
    [payload.teamId, payload.name, payload.imageUrl || null, payload.quotaTotal, payload.quotaLeft, payload.description || null, payload.status]
  );
  if (payload.status === 'active') {
    await deactivateOtherTeamSouvenirs(payload.teamId, result.insertId);
  }
  const rows = await query(
    `SELECT s.id, s.team_id AS teamId, t.name AS teamName, s.name, s.image_url AS imageUrl,
            s.quota_total AS quotaTotal, s.quota_left AS quotaLeft, s.description, s.status,
            0 AS claimCount
     FROM souvenirs s
     JOIN teams t ON t.id = s.team_id
     WHERE s.id = ?
     LIMIT 1`,
    [result.insertId]
  );
  ok(res, rows[0]);
}));

app.patch('/api/admin/souvenirs/:id', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['admin', 'captain']);
  await ensureSouvenirStatusColumn();
  const souvenirId = Number(req.params.id);
  const currentRows = await query('SELECT team_id AS teamId FROM souvenirs WHERE id = ? LIMIT 1', [souvenirId]);
  if (!currentRows[0]) return res.status(404).json({ ok: false, error: 'SOUVENIR_NOT_FOUND', message: '纪念品不存在' });
  const payload = cleanSouvenirPayload(req.body);
  if (!payload.teamId) return res.status(400).json({ ok: false, error: 'TEAM_REQUIRED', message: '请选择绑定小队' });
  if (!payload.name) return res.status(400).json({ ok: false, error: 'SOUVENIR_NAME_REQUIRED', message: '请输入纪念品名称' });
  if (user.role === 'captain') {
    await ensureCanManageTeam(user, payload.teamId);
    await ensureCanManageTeam(user, currentRows[0].teamId);
  }
  const teams = await query('SELECT id FROM teams WHERE id = ? LIMIT 1', [payload.teamId]);
  if (!teams[0]) return res.status(400).json({ ok: false, error: 'TEAM_NOT_FOUND', message: '绑定的小队不存在' });
  const result = await query(
    `UPDATE souvenirs
     SET team_id = ?, name = ?, image_url = ?, quota_total = ?, quota_left = ?, description = ?, status = ?
     WHERE id = ?`,
    [payload.teamId, payload.name, payload.imageUrl || null, payload.quotaTotal, payload.quotaLeft, payload.description || null, payload.status, souvenirId]
  );
  if (result.affectedRows === 0) return res.status(404).json({ ok: false, error: 'SOUVENIR_NOT_FOUND', message: '纪念品不存在' });
  if (payload.status === 'active') {
    await deactivateOtherTeamSouvenirs(payload.teamId, souvenirId);
  }
  const rows = await query(
    `SELECT s.id, s.team_id AS teamId, t.name AS teamName, s.name, s.image_url AS imageUrl,
            s.quota_total AS quotaTotal, s.quota_left AS quotaLeft, s.description, s.status,
            (SELECT COUNT(*) FROM souvenir_claims c WHERE c.souvenir_id = s.id) AS claimCount
     FROM souvenirs s
     JOIN teams t ON t.id = s.team_id
     WHERE s.id = ?
     LIMIT 1`,
    [souvenirId]
  );
  ok(res, rows[0]);
}));

app.delete('/api/admin/souvenirs/:id', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['admin', 'captain']);
  await ensureSouvenirStatusColumn();
  const souvenirId = Number(req.params.id);
  if (!Number.isFinite(souvenirId) || souvenirId <= 0) {
    return res.status(400).json({ ok: false, error: 'SOUVENIR_ID_INVALID' });
  }
  const currentRows = await query('SELECT team_id AS teamId FROM souvenirs WHERE id = ? LIMIT 1', [souvenirId]);
  if (!currentRows[0]) return res.status(404).json({ ok: false, error: 'SOUVENIR_NOT_FOUND' });
  if (user.role === 'captain') {
    await ensureCanManageTeam(user, currentRows[0].teamId);
  }
  const relatedRows = await query('SELECT COUNT(*) AS claimCount FROM souvenir_claims WHERE souvenir_id = ?', [souvenirId]);
  if (Number(relatedRows[0]?.claimCount || 0) > 0) {
    return res.status(400).json({
      ok: false,
      error: 'SOUVENIR_HAS_RELATED_DATA',
      message: '该纪念品已有领取记录，不能直接删除',
      data: relatedRows[0]
    });
  }
  const result = await query('DELETE FROM souvenirs WHERE id = ?', [souvenirId]);
  if (result.affectedRows === 0) return res.status(404).json({ ok: false, error: 'SOUVENIR_NOT_FOUND' });
  ok(res, { deleted: true, souvenirId });
}));

app.get('/api/me', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  ok(res, user);
}));

app.get('/api/bootstrap', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  await ensureSouvenirStatusColumn();
  await ensureProductFeaturedColumn();
  await ensureCertificateProfileColumns();
  await ensureCaptainPhotosTable();
  const listLimit = readLimit(req.query.limit, 100, 200);
  const [userRows, teams, products, souvenirs, certificates] = await Promise.all([
    query(`SELECT u.id, u.nickname, u.avatar_url AS avatarUrl, u.role, u.member_level_id AS memberLevelId,
                  l.code AS levelCode, l.name AS levelName
           FROM users u
           LEFT JOIN member_levels l ON l.id = u.member_level_id
           WHERE u.id = ? LIMIT 1`, [user.id]),
    query(`
      SELECT t.id, t.name, t.avatar_url AS avatarUrl, t.slogan, t.bonus_pool AS bonusPool, t.monthly_product_limit AS monthlyProductLimit,
             t.captain_photo_url AS captainPhotoUrl,
             (SELECT COUNT(*) FROM team_members all_tm WHERE all_tm.team_id = t.id) AS memberCount,
             t.active_count AS activeCount, t.ranking,
             ${monthlyActiveProductsExpression('t')} AS activeProducts,
             tm.role, tm.contribution, tm.active_products AS memberActiveProducts, tm.pinned
      FROM teams t
      LEFT JOIN team_members tm ON tm.team_id = t.id AND tm.user_id = ?
      ORDER BY tm.pinned DESC, t.bonus_pool DESC, t.id ASC
      LIMIT ?
    `, [user.id, listLimit]),
    query(`SELECT id, name, subtitle, brand_name AS brandName, brand_logo_url AS brandLogoUrl,
                  introduction, source_url AS sourceUrl, certificate_style AS certificateStyle,
                  certificate_avatar_enabled AS certificateAvatarEnabled, certificate_captain_photo_id AS certificateCaptainPhotoId,
                  image_url AS imageUrl, status, is_featured AS isFeatured, bonus_pool AS bonusPool,
                  (SELECT COUNT(DISTINCT pp.user_id) FROM product_participants pp WHERE pp.product_id = products.id) AS participants,
                  (SELECT COUNT(*) FROM product_participants pp WHERE pp.product_id = products.id AND pp.intent = 'want') AS wantCount,
                  (SELECT COUNT(*) FROM product_feedback f WHERE f.product_id = products.id AND f.status = 'approved') AS feedbackCount
           FROM products
           WHERE status = 'active'
             AND is_featured = 1
           ORDER BY id ASC
           LIMIT ?`, [listLimit]),
    query("SELECT id, team_id AS teamId, name, image_url AS imageUrl, quota_total AS quotaTotal, quota_left AS quotaLeft, description, status FROM souvenirs WHERE status = 'active' ORDER BY id DESC LIMIT ?", [listLimit]),
    query(`SELECT c.id, c.title, c.description, c.progress, c.required_count AS requiredCount,
                  c.status, c.issued_at AS issuedAt, c.source_product_id AS sourceProductId,
                  c.certificate_no AS certificateNo, c.version, c.recipient_name AS recipientName,
                  c.award_title AS awardTitle, c.category_text AS categoryText,
                  c.source_type AS sourceType, c.source_id AS sourceId,
                  c.certificate_style AS certificateStyle, c.certificate_avatar_enabled AS certificateAvatarEnabled,
                  c.personal_photo_url AS personalPhotoUrl, ${certificateCaptainPhotoSql('p', 't')} AS captainPhotoUrl,
                  t.name AS teamName, p.name AS productName
           FROM certificates c
           LEFT JOIN teams t ON t.id = c.team_id
           LEFT JOIN products p ON p.id = c.source_product_id
           WHERE c.user_id = ?
           ORDER BY c.id ASC`, [user.id])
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
  await ensureProductFeaturedColumn();
  const user = await optionalAuth(req);
  const userId = user?.id || 0;
  const limit = readLimit(req.query.limit, 100, 200);
  const rows = await query(`
      SELECT t.id, t.name, t.avatar_url AS avatarUrl, t.slogan, t.leader_user_id AS leaderUserId, t.bonus_pool AS bonusPool,
           t.monthly_product_limit AS monthlyProductLimit,
           (SELECT COUNT(*) FROM team_members all_tm WHERE all_tm.team_id = t.id) AS memberCount,
           t.active_count AS activeCount, t.ranking, tm.role, tm.contribution,
           ${monthlyActiveProductsExpression('t')} AS activeProducts,
           tm.active_products AS memberActiveProducts, tm.pinned,
           CASE WHEN tm.user_id IS NULL THEN 0 ELSE 1 END AS joined
    FROM teams t
    LEFT JOIN team_members tm ON tm.team_id = t.id AND tm.user_id = ?
    ORDER BY joined DESC, tm.pinned DESC, t.bonus_pool DESC, t.id ASC
    LIMIT ?
  `, [userId, limit]);
  ok(res, rows);
}));

app.get('/api/teams/:id', asyncRoute(async (req, res) => {
  const rows = await query('SELECT * FROM teams WHERE id = ? LIMIT 1', [req.params.id]);
  if (!rows[0]) return res.status(404).json({ ok: false, error: 'TEAM_NOT_FOUND' });
  ok(res, rows[0]);
}));

app.get('/api/teams/:id/leaderboard', asyncRoute(async (req, res) => {
  const user = await optionalAuth(req);
  const teamId = Number(req.params.id);
  const teamRows = await query(
    `SELECT id, name, slogan, bonus_pool AS bonusPool, monthly_product_limit AS monthlyProductLimit,
            (SELECT COUNT(*) FROM team_members WHERE team_id = teams.id) AS memberCount,
            active_count AS activeCount
     FROM teams
     WHERE id = ?
     LIMIT 1`,
    [teamId]
  );
  const team = teamRows[0];
  if (!team) return res.status(404).json({ ok: false, error: 'TEAM_NOT_FOUND' });

  const rows = await query(
    `SELECT tm.user_id AS userId, u.nickname, u.avatar_url AS avatarUrl, tm.role,
            tm.contribution, tm.active_products AS activeProducts, tm.joined_at AS joinedAt
     FROM team_members tm
     JOIN users u ON u.id = tm.user_id
     WHERE tm.team_id = ?
     ORDER BY tm.contribution DESC, tm.active_products DESC, tm.joined_at ASC, tm.user_id ASC
     LIMIT 100`,
    [teamId]
  );
  const leaderboard = rows.map((row, index) => ({
    userId: row.userId,
    nickname: row.nickname,
    avatarUrl: row.avatarUrl,
    role: row.role,
    contribution: Number(row.contribution || 0),
    activeProducts: Number(row.activeProducts || 0),
    ranking: index + 1
  }));
  const myRank = user?.id ? leaderboard.find((row) => Number(row.userId) === Number(user.id)) || null : null;
  ok(res, {
    team,
    leaderboard,
    myRank: myRank
      ? { ranking: myRank.ranking, contribution: myRank.contribution, activeProducts: myRank.activeProducts }
      : { ranking: 0, contribution: 0, activeProducts: 0 }
  });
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
  const memberRows = await query('SELECT role FROM team_members WHERE user_id = ? AND team_id = ? LIMIT 1', [userId, teamId]);
  if (memberRows[0]?.role === 'leader') {
    return res.status(400).json({ ok: false, error: 'TEAM_LEADER_CANNOT_LEAVE', message: '队长不能直接退出自己管理的小队' });
  }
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
  await ensureProductFeaturedColumn();
  const user = await optionalAuth(req);
  const userId = user?.id || 0;
  const limit = readLimit(req.query.limit, 100, 200);
  const rows = await query(`
    SELECT p.id, p.name, p.subtitle, p.brand_name AS brandName, p.brand_logo_url AS brandLogoUrl,
           p.introduction, p.source_url AS sourceUrl, p.certificate_style AS certificateStyle,
           p.certificate_avatar_enabled AS certificateAvatarEnabled, p.certificate_captain_photo_id AS certificateCaptainPhotoId,
           ${certificateCaptainPhotoSql('p', 't')} AS certificateCaptainPhotoUrl,
           p.image_url AS imageUrl, p.status, p.is_featured AS isFeatured, p.bonus_pool AS bonusPool,
           p.created_at AS createdAt,
           COUNT(DISTINCT all_pp.user_id) AS participants,
           COUNT(DISTINCT want_pp.user_id) AS wantCount,
           COUNT(DISTINCT approved_feedback.id) AS feedbackCount,
           p.current_team_id AS currentTeamId, t.name AS teamName, t.avatar_url AS teamAvatarUrl,
           MAX(CASE WHEN pp.intent = 'join' THEN 1 ELSE 0 END) AS joined,
           MAX(CASE WHEN pp.intent = 'want' THEN 1 ELSE 0 END) AS wanted
    FROM products p
    LEFT JOIN teams t ON t.id = p.current_team_id
    LEFT JOIN product_participants pp ON pp.product_id = p.id AND pp.user_id = ?
    LEFT JOIN product_participants all_pp ON all_pp.product_id = p.id
    LEFT JOIN product_participants want_pp ON want_pp.product_id = p.id AND want_pp.intent = 'want'
    LEFT JOIN product_feedback approved_feedback ON approved_feedback.product_id = p.id AND approved_feedback.status = 'approved'
  WHERE p.status = 'active'
    AND p.is_featured = 1
    GROUP BY p.id
    ORDER BY p.id ASC
    LIMIT ?
  `, [userId, limit]);
  ok(res, rows);
}));

app.get('/api/products/:id', asyncRoute(async (req, res) => {
  await ensureProductFeaturedColumn();
  const rows = await query(
    `SELECT products.id, products.name, products.subtitle, products.brand_name AS brandName, products.brand_logo_url AS brandLogoUrl,
            products.introduction, products.source_url AS sourceUrl, products.certificate_style AS certificateStyle,
            products.certificate_avatar_enabled AS certificateAvatarEnabled, products.certificate_captain_photo_id AS certificateCaptainPhotoId,
            ${certificateCaptainPhotoSql('products', 't')} AS certificateCaptainPhotoUrl,
            products.image_url AS imageUrl,
            products.status, products.is_featured AS isFeatured, products.bonus_pool AS bonusPool,
            (SELECT COUNT(DISTINCT pp.user_id) FROM product_participants pp WHERE pp.product_id = products.id) AS participants,
            (SELECT COUNT(*) FROM product_participants pp WHERE pp.product_id = products.id AND pp.intent = 'want') AS wantCount,
            (SELECT COUNT(*) FROM product_feedback f WHERE f.product_id = products.id AND f.status = 'approved') AS feedbackCount,
            products.current_team_id AS currentTeamId,
            t.name AS teamName, t.avatar_url AS teamAvatarUrl
     FROM products
     LEFT JOIN teams t ON t.id = products.current_team_id
     WHERE products.id = ?
     LIMIT 1`,
    [req.params.id]
  );
  if (!rows[0]) return res.status(404).json({ ok: false, error: 'PRODUCT_NOT_FOUND' });
  ok(res, rows[0]);
}));

app.get('/api/products/:id/insights', asyncRoute(async (req, res) => {
  const user = await optionalAuth(req);
  ok(res, await buildProductInsights(Number(req.params.id), user?.id || 0));
}));

app.get('/api/products/:id/leaderboard', asyncRoute(async (req, res) => {
  const user = await optionalAuth(req);
  ok(res, await buildProductLeaderboard(Number(req.params.id), user?.id || 0));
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
	     ON DUPLICATE KEY UPDATE intent = VALUES(intent), updated_at = CURRENT_TIMESTAMP`,
	    [user.id, productId, intent]
	  );
  await refreshProductCounters(productId);
  ok(res, { productId, intent });
}));

app.post('/api/products/:id/price-vote', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  const productId = Number(req.params.id);
  const products = await query('SELECT * FROM products WHERE id = ? LIMIT 1', [productId]);
  const product = products[0];
  if (!product) return res.status(404).json({ ok: false, error: 'PRODUCT_NOT_FOUND' });
  const option = String(req.body.option || '').trim();
  const options = priceVoteOptions(product);
  if (!options.includes(option)) {
    return res.status(400).json({ ok: false, error: 'PRICE_OPTION_INVALID', message: '请选择有效价格选项' });
  }
  await ensureProductInteractionTables();
  await query(
    `INSERT INTO product_price_votes (user_id, product_id, option_label)
     VALUES (?, ?, ?)
     ON DUPLICATE KEY UPDATE option_label = VALUES(option_label), updated_at = CURRENT_TIMESTAMP`,
    [user.id, productId, option]
  );
  ok(res, await buildProductInsights(productId, user.id));
}));

app.post('/api/product-feedback', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  const productId = Number(req.body.productId);
  if (!productId) return res.status(400).json({ ok: false, error: 'PRODUCT_REQUIRED' });
  await ensureCanSubmitForProduct(user, productId);
  const pendingRows = await query(
    `SELECT id
     FROM product_feedback
     WHERE user_id = ? AND product_id = ? AND status IN ('submitted', 'supplement')
     ORDER BY id DESC
     LIMIT 1`,
    [user.id, productId]
  );
  let feedbackId = pendingRows[0]?.id || 0;
  if (feedbackId) {
    await query(
      `UPDATE product_feedback
       SET duration = ?, likes = ?, dislikes = ?, image_urls = CAST(? AS JSON), proof_urls = CAST(? AS JSON),
           status = 'submitted', review_note = NULL, reviewed_by = NULL, reviewed_at = NULL
       WHERE id = ?`,
      [
        req.body.duration || '',
        req.body.likes || '',
        req.body.dislikes || '',
        JSON.stringify(req.body.imageUrls || []),
        JSON.stringify(req.body.proofUrls || []),
        feedbackId
      ]
    );
  } else {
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
    feedbackId = result.insertId;
  }
  await refreshProductCounters(productId);
  await createMessage(user.id, feedbackId === pendingRows[0]?.id ? '反馈已更新' : '反馈已提交', feedbackId === pendingRows[0]?.id ? '你的待审核反馈已更新给队长。' : '你的真实反馈已提交给队长审核。', 'feedback');
  const rows = await query('SELECT * FROM product_feedback WHERE id = ? LIMIT 1', [feedbackId]);
  ok(res, rows[0]);
}));

app.post('/api/proof-uploads', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  const imageUrls = req.body.imageUrls || [];
  if (!Array.isArray(imageUrls) || imageUrls.length === 0) {
    return res.status(400).json({ ok: false, error: 'PROOF_IMAGE_REQUIRED', message: '请先上传实拍或截图' });
  }
  const productId = Number(req.body.productId || 0);
  if (!productId) {
    return res.status(400).json({ ok: false, error: 'PRODUCT_REQUIRED', message: '请选择对应产品' });
  }
  await ensureCanSubmitForProduct(user, productId);
  await ensureProofReviewColumns();
  const kind = req.body.kind || 'product';
  const pendingRows = await query(
    `SELECT id
     FROM proof_uploads
     WHERE user_id = ? AND product_id = ? AND kind = ? AND status IN ('submitted', 'supplement')
     ORDER BY id DESC
     LIMIT 1`,
    [user.id, productId, kind]
  );
  let proofId = pendingRows[0]?.id || 0;
  if (proofId) {
    await query(
      `UPDATE proof_uploads
       SET image_urls = CAST(? AS JSON), note = ?, status = 'submitted',
           review_note = NULL, reviewed_by = NULL, reviewed_at = NULL
       WHERE id = ?`,
      [JSON.stringify(imageUrls), req.body.note || '', proofId]
    );
  } else {
    const result = await query(
      `INSERT INTO proof_uploads (user_id, product_id, kind, image_urls, note, status)
       VALUES (?, ?, ?, CAST(? AS JSON), ?, 'submitted')`,
      [
        user.id,
        productId,
        kind,
        JSON.stringify(imageUrls),
        req.body.note || ''
      ]
    );
    proofId = result.insertId;
  }
  const updatedExisting = proofId === pendingRows[0]?.id;
  await createMessage(user.id, updatedExisting ? '上传记录已更新' : '上传记录已提交', updatedExisting ? '你的待审核实拍或截图资料已更新。' : '你的实拍或截图资料已进入审核队列。', 'proof');
  ok(res, { id: proofId, imageUrls });
}));

app.post('/api/proof-uploads/:id/review', asyncRoute(async (req, res) => {
  const reviewer = await requireAuth(req, ['captain', 'admin']);
  await ensureProofReviewColumns();
  const action = normalizeReviewAction(req.body.action);
  const note = String(req.body.note || '');
  const rows = await query(`
    SELECT u.*, p.current_team_id AS teamId, p.name AS productName
    FROM proof_uploads u
    LEFT JOIN products p ON p.id = u.product_id
    WHERE u.id = ?
    LIMIT 1
  `, [req.params.id]);
  const proof = rows[0];
  if (!proof) return res.status(404).json({ ok: false, error: 'PROOF_UPLOAD_NOT_FOUND' });
  const shouldIssueCertificate = action === 'approved' && proof.status !== 'approved';

  if (proof.teamId) {
    await ensureCanManageTeam(reviewer, proof.teamId);
  } else if (reviewer.role !== 'admin') {
    const scopeRows = await query(
      `SELECT tm.team_id AS teamId
       FROM team_members tm
       JOIN teams t ON t.id = tm.team_id
       WHERE tm.user_id = ? AND t.leader_user_id = ?
       LIMIT 1`,
      [proof.user_id, reviewer.id]
    );
    if (!scopeRows[0]) {
      const error = new Error('FORBIDDEN');
      error.status = 403;
      throw error;
    }
  }

  await query(
    'UPDATE proof_uploads SET status = ?, review_note = ?, reviewed_by = ?, reviewed_at = CURRENT_TIMESTAMP WHERE id = ?',
    [action, note, reviewer.id, req.params.id]
  );
  await query(
    'INSERT INTO review_records (reviewer_id, target_type, target_id, action, note) VALUES (?, ?, ?, ?, ?)',
    [reviewer.id, 'proof_upload', req.params.id, action, note]
  );
  const message = action === 'approved'
    ? '你的实拍或截图资料已通过审核，可用于纪念品领取条件。'
    : note || '你的实拍或截图资料审核状态已更新。';
  await createMessage(proof.user_id, '上传资料审核已更新', message, 'proof_review');
  if (shouldIssueCertificate) {
    const issued = await issueCertificateVersion({
      userId: proof.user_id,
      productId: proof.product_id,
      sourceType: proof.kind === 'receipt' ? 'receipt' : 'proof',
      sourceId: proof.id
    });
    if (issued?.certificateNo) {
      await createMessage(
        proof.user_id,
        `荣誉证书第 ${issued.version} 版已生成`,
        `你的证书编号为 ${issued.certificateNo}，可前往证书页面查看和保存。`,
        'certificate_issued'
      );
    }
  }

  const updated = await query(`
    SELECT u.id, u.user_id AS userId, u.product_id AS productId, u.kind,
           u.image_urls AS imageUrls, u.note, u.status, u.review_note AS reviewNote,
           u.created_at AS createdAt, u.reviewed_at AS reviewedAt,
           p.name AS productName, p.current_team_id AS teamId, t.name AS teamName
    FROM proof_uploads u
    LEFT JOIN products p ON p.id = u.product_id
    LEFT JOIN teams t ON t.id = p.current_team_id
    WHERE u.id = ?
    LIMIT 1
  `, [req.params.id]);
  ok(res, updated[0]);
}));

app.post('/api/product-feedback/:id/review', asyncRoute(async (req, res) => {
  const reviewer = await requireAuth(req, ['captain', 'admin']);
  const action = normalizeReviewAction(req.body.action);
  const note = String(req.body.note || '');
  const rows = await query(`
    SELECT f.*, p.current_team_id AS teamId
    FROM product_feedback f
    JOIN products p ON p.id = f.product_id
    WHERE f.id = ?
    LIMIT 1
  `, [req.params.id]);
  if (!rows[0]) return res.status(404).json({ ok: false, error: 'FEEDBACK_NOT_FOUND' });
  await ensureCanManageTeam(reviewer, rows[0].teamId);
  const shouldReward = action === 'approved' && rows[0].status !== 'approved';
  await query(
    `UPDATE product_feedback
     SET status = ?, review_note = ?, reviewed_by = ?, reviewed_at = CURRENT_TIMESTAMP
     WHERE id = ?`,
    [action, note, reviewer.id, req.params.id]
  );
  if (shouldReward) await applyApprovedFeedbackReward(rows[0]);
  await refreshProductCounters(rows[0].product_id);
  await query(
    'INSERT INTO review_records (reviewer_id, target_type, target_id, action, note) VALUES (?, ?, ?, ?, ?)',
    [reviewer.id, 'product_feedback', req.params.id, action, note]
  );
  await createMessage(rows[0].user_id, '反馈审核已更新', action === 'approved' ? '你的反馈已通过审核，贡献值已更新。' : note || '你的反馈审核状态已更新。', 'feedback_review');
  const updated = await query('SELECT * FROM product_feedback WHERE id = ? LIMIT 1', [req.params.id]);
  ok(res, updated[0]);
}));

app.post('/api/product-recommendations', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  const name = String(req.body.name || '').trim();
  if (!name) return res.status(400).json({ ok: false, error: 'NAME_REQUIRED' });
  const teamId = Number(req.body.teamId || 0);
  if (!teamId) {
    return res.status(400).json({ ok: false, error: 'TEAM_REQUIRED', message: '请选择要提交给哪个小队' });
  }
  const memberRows = await query('SELECT role FROM team_members WHERE user_id = ? AND team_id = ? LIMIT 1', [user.id, teamId]);
  if (!memberRows[0] && user.role !== 'admin') {
    return res.status(403).json({ ok: false, error: 'TEAM_NOT_JOINED', message: '请先加入该小队再提交推荐' });
  }
  const result = await query(
    `INSERT INTO product_recommendations
       (user_id, team_id, name, category, image_urls, channel, reference_price, reason, relation_text, status)
     VALUES (?, ?, ?, ?, CAST(? AS JSON), ?, ?, ?, ?, 'submitted')`,
    [
      user.id,
      teamId,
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
  await ensureRecommendationProductColumn();
  await ensureProductFeaturedColumn();
  const action = normalizeReviewAction(req.body.action);
  const note = String(req.body.note || '');
  const rows = await query('SELECT * FROM product_recommendations WHERE id = ? LIMIT 1', [req.params.id]);
  if (!rows[0]) return res.status(404).json({ ok: false, error: 'RECOMMENDATION_NOT_FOUND' });
  await ensureCanManageTeam(reviewer, rows[0].team_id);
  const shouldCreateProduct = action === 'approved' && rows[0].status !== 'approved';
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
  if (shouldCreateProduct) {
    const recommendationImages = Array.isArray(rows[0].image_urls)
      ? JSON.stringify(rows[0].image_urls)
      : String(rows[0].image_urls || '[]');
    const productResult = await query(
      `INSERT INTO products (name, subtitle, image_url, status, is_featured, bonus_pool, participants, want_count, feedback_count, current_team_id)
       VALUES (?, ?, JSON_UNQUOTE(JSON_EXTRACT(?, '$[0]')), 'collecting', 1, 0, 0, 0, 0, ?)`,
      [rows[0].name, rows[0].reason || rows[0].category || '', recommendationImages, rows[0].team_id || null]
    );
    await query(
      'UPDATE product_recommendations SET created_product_id = ? WHERE id = ?',
      [productResult.insertId, req.params.id]
    );
  }
  await createMessage(rows[0].user_id, '产品推荐审核已更新', action === 'approved' ? '你的推荐已通过，产品已进入产品库。' : note || '你的产品推荐审核状态已更新。', 'recommendation_review');
  const updated = await query('SELECT * FROM product_recommendations WHERE id = ? LIMIT 1', [req.params.id]);
  ok(res, updated[0]);
}));

app.get('/api/certificates', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  await ensureCertificateProfileColumns();
  await ensureCaptainPhotosTable();
  const rows = await query(
    `SELECT c.id, c.title, c.description, c.progress, c.required_count AS requiredCount,
            c.status, c.issued_at AS issuedAt, c.source_product_id AS sourceProductId,
            c.certificate_no AS certificateNo, c.version, c.recipient_name AS recipientName,
            c.award_title AS awardTitle, c.category_text AS categoryText,
            c.source_type AS sourceType, c.source_id AS sourceId,
            c.certificate_style AS certificateStyle, c.certificate_avatar_enabled AS certificateAvatarEnabled,
            c.personal_photo_url AS personalPhotoUrl, ${certificateCaptainPhotoSql('p', 't')} AS captainPhotoUrl,
            t.name AS teamName, p.name AS productName
     FROM certificates c
     LEFT JOIN teams t ON t.id = c.team_id
     LEFT JOIN products p ON p.id = c.source_product_id
     WHERE c.user_id = ?
     ORDER BY c.id ASC`,
    [user.id]
  );
  ok(res, rows);
}));

app.get('/api/certificates/verify/:certificateNo', asyncRoute(async (req, res) => {
  await ensureCertificateProfileColumns();
  await ensureCaptainPhotosTable();
  const certificateNo = String(req.params.certificateNo || '').trim();
  const rows = await query(
    `SELECT c.id, c.title, c.description, c.progress, c.required_count AS requiredCount,
            c.status, c.issued_at AS issuedAt, c.source_product_id AS sourceProductId,
            c.certificate_no AS certificateNo, c.version, c.recipient_name AS recipientName,
            c.award_title AS awardTitle, c.category_text AS categoryText,
            c.source_type AS sourceType, c.source_id AS sourceId,
            c.certificate_style AS certificateStyle, c.certificate_avatar_enabled AS certificateAvatarEnabled,
            c.personal_photo_url AS personalPhotoUrl, ${certificateCaptainPhotoSql('p', 't')} AS captainPhotoUrl,
            t.name AS teamName, p.name AS productName
     FROM certificates c
     LEFT JOIN teams t ON t.id = c.team_id
     LEFT JOIN products p ON p.id = c.source_product_id
     WHERE c.certificate_no = ?
     LIMIT 1`,
    [certificateNo]
  );
  if (!rows[0]) return res.status(404).json({ ok: false, error: 'CERTIFICATE_NOT_FOUND', message: '没有查询到该证书编号' });
  ok(res, rows[0]);
}));

app.get('/api/certificates/:id', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  await ensureCertificateProfileColumns();
  await ensureCaptainPhotosTable();
  const rows = await query(
    `SELECT c.id, c.title, c.description, c.progress, c.required_count AS requiredCount,
            c.status, c.issued_at AS issuedAt, c.source_product_id AS sourceProductId,
            c.certificate_no AS certificateNo, c.version, c.recipient_name AS recipientName,
            c.award_title AS awardTitle, c.category_text AS categoryText,
            c.source_type AS sourceType, c.source_id AS sourceId,
            c.certificate_style AS certificateStyle, c.certificate_avatar_enabled AS certificateAvatarEnabled,
            c.personal_photo_url AS personalPhotoUrl, ${certificateCaptainPhotoSql('p', 't')} AS captainPhotoUrl,
            t.name AS teamName, p.name AS productName
     FROM certificates c
     LEFT JOIN teams t ON t.id = c.team_id
     LEFT JOIN products p ON p.id = c.source_product_id
     WHERE c.id = ? AND c.user_id = ?
     LIMIT 1`,
    [req.params.id, user.id]
  );
  if (!rows[0]) return res.status(404).json({ ok: false, error: 'CERTIFICATE_NOT_FOUND' });
  ok(res, rows[0]);
}));

app.patch('/api/certificates/:id/personal-photo', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  await ensureCertificateProfileColumns();
  await ensureCaptainPhotosTable();
  const certificateId = Number(req.params.id);
  const photoUrl = String(req.body?.photoUrl || req.body?.personalPhotoUrl || req.body?.personal_photo_url || '').trim();
  if (!photoUrl || (!/^https?:\/\//.test(photoUrl) && !photoUrl.startsWith('/'))) {
    return res.status(400).json({ ok: false, error: 'PHOTO_URL_INVALID', message: '请先选择形象照片' });
  }
  const rows = await query(
    'SELECT id, certificate_avatar_enabled AS certificateAvatarEnabled FROM certificates WHERE id = ? AND user_id = ? LIMIT 1',
    [certificateId, user.id]
  );
  if (!rows[0]) return res.status(404).json({ ok: false, error: 'CERTIFICATE_NOT_FOUND' });
  if (Number(rows[0].certificateAvatarEnabled || 0) !== 1) {
    return res.status(400).json({ ok: false, error: 'CERTIFICATE_PHOTO_DISABLED', message: '该证书样式暂未开启融合形象照' });
  }
  await query('UPDATE certificates SET personal_photo_url = ? WHERE id = ? AND user_id = ?', [photoUrl, certificateId, user.id]);
  const updated = await query(
    `SELECT c.id, c.title, c.description, c.progress, c.required_count AS requiredCount,
            c.status, c.issued_at AS issuedAt, c.source_product_id AS sourceProductId,
            c.certificate_no AS certificateNo, c.version, c.recipient_name AS recipientName,
            c.award_title AS awardTitle, c.category_text AS categoryText,
            c.source_type AS sourceType, c.source_id AS sourceId,
            c.certificate_style AS certificateStyle, c.certificate_avatar_enabled AS certificateAvatarEnabled,
            c.personal_photo_url AS personalPhotoUrl, ${certificateCaptainPhotoSql('p', 't')} AS captainPhotoUrl,
            t.name AS teamName, p.name AS productName
     FROM certificates c
     LEFT JOIN teams t ON t.id = c.team_id
     LEFT JOIN products p ON p.id = c.source_product_id
     WHERE c.id = ? AND c.user_id = ?
     LIMIT 1`,
    [certificateId, user.id]
  );
  ok(res, updated[0]);
}));

app.get('/api/messages', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  const limit = Math.min(Math.max(Number(req.query.limit || 100), 1), 200);
  const rows = await query(
    `SELECT id, title, content, type, is_read AS isRead, created_at AS createdAt
     FROM messages
     WHERE user_id = ?
     ORDER BY is_read ASC, id DESC
     LIMIT ?`,
    [user.id, limit]
  );
  ok(res, rows);
}));

app.get('/api/messages/unread-count', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  const rows = await query(
    'SELECT COUNT(*) AS unreadCount FROM messages WHERE user_id = ? AND is_read = 0',
    [user.id]
  );
  ok(res, { unreadCount: Number(rows[0]?.unreadCount || 0) });
}));

app.get('/api/messages/:id', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  const rows = await query(
    `SELECT id, title, content, type, is_read AS isRead, created_at AS createdAt
     FROM messages
     WHERE id = ? AND user_id = ?
     LIMIT 1`,
    [req.params.id, user.id]
  );
  if (!rows[0]) return res.status(404).json({ ok: false, error: 'MESSAGE_NOT_FOUND' });
  ok(res, rows[0]);
}));

app.patch('/api/messages/:id/read', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  await query('UPDATE messages SET is_read = 1 WHERE id = ? AND user_id = ?', [req.params.id, user.id]);
  const rows = await query(
    `SELECT id, title, content, type, is_read AS isRead, created_at AS createdAt
     FROM messages
     WHERE id = ? AND user_id = ?
     LIMIT 1`,
    [req.params.id, user.id]
  );
  if (!rows[0]) return res.status(404).json({ ok: false, error: 'MESSAGE_NOT_FOUND' });
  ok(res, rows[0]);
}));

app.get('/api/captain/dashboard', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['captain', 'admin']);
  await ensureRecommendationProductColumn();
  await ensureCaptainPhotosTable();
  const [teams, pendingFeedback, pendingRecommendations, pendingProofUploads, pendingSouvenirClaims, messages] = await Promise.all([
    query(
      `SELECT id, name, avatar_url AS avatarUrl, captain_photo_url AS captainPhotoUrl,
              slogan, bonus_pool AS bonusPool, monthly_product_limit AS monthlyProductLimit,
              (SELECT COUNT(*) FROM team_members all_tm WHERE all_tm.team_id = teams.id) AS memberCount,
              active_count AS activeCount, ranking
       FROM teams
       WHERE leader_user_id = ? OR ? = 'admin'
       ORDER BY is_pinned DESC, id ASC`,
      [user.id, user.role]
    ),
    query(
      `SELECT f.id, f.user_id AS userId, f.product_id AS productId, p.name AS productName,
              p.current_team_id AS teamId, t.name AS teamName, u.nickname, u.phone AS username,
              f.duration, f.likes, f.dislikes, f.image_urls AS imageUrls, f.proof_urls AS proofUrls,
              f.status, f.review_note AS reviewNote, f.created_at AS createdAt
       FROM product_feedback f
       JOIN products p ON p.id = f.product_id
       JOIN users u ON u.id = f.user_id
       LEFT JOIN teams t ON t.id = p.current_team_id
       WHERE f.status IN ('submitted', 'supplement')
         AND (? = 'admin' OR t.leader_user_id = ?)
       ORDER BY f.id DESC
       LIMIT 50`,
      [user.role, user.id]
    ),
    query(
	      `SELECT r.id, r.user_id AS userId, r.team_id AS teamId, t.name AS teamName, u.nickname, u.phone AS username,
	              r.name, r.category,
		              r.image_urls AS imageUrls, r.channel, r.reference_price AS referencePrice,
		              r.reason, r.relation_text AS relation, r.status, r.review_note AS reviewNote,
		              r.created_product_id AS createdProductId,
		              r.created_at AS createdAt
	       FROM product_recommendations r
	       JOIN users u ON u.id = r.user_id
	       LEFT JOIN teams t ON t.id = r.team_id
       WHERE r.status IN ('submitted', 'supplement')
         AND (? = 'admin' OR t.leader_user_id = ?)
      ORDER BY r.id DESC
      LIMIT 50`,
      [user.role, user.id]
    ),
    listCaptainProofUploads(user),
    listCaptainSouvenirClaims(user),
    query(
      `SELECT id, title, content, type, is_read AS isRead, created_at AS createdAt
       FROM messages
       WHERE user_id = ?
       ORDER BY id DESC
       LIMIT 20`,
      [user.id]
    )
  ]);
  ok(res, { teams, pendingFeedback, pendingRecommendations, pendingProofUploads, pendingSouvenirClaims, messages });
}));

app.get('/api/captain/photos', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['captain', 'admin']);
  await ensureCaptainPhotosTable();
  const rows = await query(
    `SELECT id, photo_url AS photoUrl, is_primary AS isPrimary, status, created_at AS createdAt
     FROM captain_photos
     WHERE user_id = ? AND status = 'active'
     ORDER BY is_primary DESC, id DESC`,
    [user.id]
  );
  ok(res, rows);
}));

app.post('/api/captain/photos', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['captain', 'admin']);
  await ensureCaptainPhotosTable();
  const photoUrl = String(req.body?.photoUrl || req.body?.photo_url || '').trim();
  if (!photoUrl || (!/^https?:\/\//.test(photoUrl) && !photoUrl.startsWith('/'))) {
    return res.status(400).json({ ok: false, error: 'CAPTAIN_PHOTO_URL_INVALID', message: '请先选择形象照' });
  }
  const countRows = await query(
    "SELECT COUNT(*) AS count FROM captain_photos WHERE user_id = ? AND status = 'active'",
    [user.id]
  );
  const shouldBePrimary = Number(countRows[0]?.count || 0) === 0 || req.body?.isPrimary === true || Number(req.body?.isPrimary || 0) === 1;
  const result = await query(
    'INSERT INTO captain_photos (user_id, photo_url, is_primary) VALUES (?, ?, ?)',
    [user.id, photoUrl, shouldBePrimary ? 1 : 0]
  );
  if (shouldBePrimary) {
    await query('UPDATE captain_photos SET is_primary = CASE WHEN id = ? THEN 1 ELSE 0 END WHERE user_id = ? AND status = "active"', [result.insertId, user.id]);
  }
  const rows = await query(
    'SELECT id, photo_url AS photoUrl, is_primary AS isPrimary, status, created_at AS createdAt FROM captain_photos WHERE id = ? AND user_id = ? LIMIT 1',
    [result.insertId, user.id]
  );
  ok(res, rows[0]);
}));

app.patch('/api/captain/photos/:id', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['captain', 'admin']);
  await ensureCaptainPhotosTable();
  const photoId = Number(req.params.id);
  const rows = await query('SELECT id FROM captain_photos WHERE id = ? AND user_id = ? AND status = "active" LIMIT 1', [photoId, user.id]);
  if (!rows[0]) return res.status(404).json({ ok: false, error: 'CAPTAIN_PHOTO_NOT_FOUND', message: '形象照不存在' });
  if (req.body?.isPrimary === true || Number(req.body?.isPrimary || 0) === 1) {
    await query('UPDATE captain_photos SET is_primary = CASE WHEN id = ? THEN 1 ELSE 0 END WHERE user_id = ? AND status = "active"', [photoId, user.id]);
  }
  const updated = await query(
    'SELECT id, photo_url AS photoUrl, is_primary AS isPrimary, status, created_at AS createdAt FROM captain_photos WHERE id = ? AND user_id = ? LIMIT 1',
    [photoId, user.id]
  );
  ok(res, updated[0]);
}));

app.delete('/api/captain/photos/:id', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['captain', 'admin']);
  await ensureCaptainPhotosTable();
  const photoId = Number(req.params.id);
  const rows = await query('SELECT id, is_primary AS isPrimary FROM captain_photos WHERE id = ? AND user_id = ? AND status = "active" LIMIT 1', [photoId, user.id]);
  if (!rows[0]) return res.status(404).json({ ok: false, error: 'CAPTAIN_PHOTO_NOT_FOUND', message: '形象照不存在' });
  await query('UPDATE captain_photos SET status = "deleted", is_primary = 0 WHERE id = ? AND user_id = ?', [photoId, user.id]);
  if (Number(rows[0].isPrimary || 0) === 1) {
    const fallbackRows = await query(
      'SELECT id FROM captain_photos WHERE user_id = ? AND status = "active" ORDER BY id DESC LIMIT 1',
      [user.id]
    );
    if (fallbackRows[0]) {
      await query('UPDATE captain_photos SET is_primary = CASE WHEN id = ? THEN 1 ELSE 0 END WHERE user_id = ? AND status = "active"', [fallbackRows[0].id, user.id]);
    }
  }
  ok(res, { deleted: true, id: photoId });
}));

app.get('/api/captain/proof-uploads', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['captain', 'admin']);
  ok(res, await listCaptainProofUploads(user));
}));

app.get('/api/captain/souvenir-claims', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['captain', 'admin']);
  ok(res, await listCaptainSouvenirClaims(user));
}));

app.post('/api/captain/souvenir-claims/:id/review', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['captain', 'admin']);
  const claimId = Number(req.params.id);
  const action = String(req.body.action || '').trim();
  if (!['approved', 'rejected', 'shipped'].includes(action)) {
    return res.status(400).json({ ok: false, error: 'INVALID_SOUVENIR_ACTION' });
  }

  const rows = await query(
    `SELECT c.id, c.user_id AS userId, c.status, c.souvenir_id AS souvenirId,
            s.name AS souvenirName, s.team_id AS teamId, s.quota_left AS quotaLeft
     FROM souvenir_claims c
     JOIN souvenirs s ON s.id = c.souvenir_id
     WHERE c.id = ?
     LIMIT 1`,
    [claimId]
  );
  const claim = rows[0];
  if (!claim) return res.status(404).json({ ok: false, error: 'SOUVENIR_CLAIM_NOT_FOUND' });

  await ensureCanManageTeam(user, claim.teamId);

  if (claim.status === 'shipped' && action !== 'shipped') {
    return res.status(400).json({ ok: false, error: 'SOUVENIR_ALREADY_SHIPPED', message: '已发放的领取记录不能再修改' });
  }
  if (action === 'shipped' && !['approved', 'shipped'].includes(claim.status)) {
    return res.status(400).json({ ok: false, error: 'SOUVENIR_APPROVAL_REQUIRED', message: '请先通过领取申请再标记发放' });
  }
  if (claim.status === 'rejected' && action !== 'rejected' && Number(claim.quotaLeft || 0) <= 0) {
    return res.status(400).json({ ok: false, error: 'SOUVENIR_QUOTA_FULL', message: '纪念品名额已满，不能重新通过该申请' });
  }

  const conn = await pool.getConnection();
  try {
    await conn.beginTransaction();
    await conn.execute(
      'UPDATE souvenir_claims SET status = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?',
      [action, claimId]
    );
    if (action === 'rejected' && claim.status !== 'rejected') {
      await conn.execute('UPDATE souvenirs SET quota_left = LEAST(quota_left + 1, quota_total) WHERE id = ?', [claim.souvenirId]);
    }
    if (claim.status === 'rejected' && action !== 'rejected') {
      await conn.execute('UPDATE souvenirs SET quota_left = GREATEST(quota_left - 1, 0) WHERE id = ?', [claim.souvenirId]);
    }
    await conn.commit();
  } catch (error) {
    await conn.rollback();
    throw error;
  } finally {
    conn.release();
  }

  const titleMap = {
    approved: '纪念品领取申请已通过',
    rejected: '纪念品领取申请未通过',
    shipped: '纪念品已发放'
  };
  const contentMap = {
    approved: `你的「${claim.souvenirName}」领取申请已通过，队长会尽快安排发放。`,
    rejected: `你的「${claim.souvenirName}」领取申请未通过，请检查领取条件后重新提交。`,
    shipped: `你的「${claim.souvenirName}」已标记发放，请留意收货信息。`
  };
  if (claim.status !== action) {
    await createMessage(claim.userId, titleMap[action], contentMap[action], `souvenir_${action}`);
  }

  const updated = await listCaptainSouvenirClaims(user);
  ok(res, updated.find((item) => Number(item.id) === claimId) || { id: claimId, status: action });
}));

app.patch('/api/captain/teams/:id/settings', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['captain', 'admin']);
  await ensureTeamCaptainPhotoColumn();
  const teamId = Number(req.params.id);
  const teams = await query('SELECT * FROM teams WHERE id = ? AND (leader_user_id = ? OR ? = "admin") LIMIT 1', [teamId, user.id, user.role]);
  if (!teams[0]) return res.status(404).json({ ok: false, error: 'TEAM_NOT_FOUND' });
  const captainPhotoUrl = req.body.captainPhotoUrl ?? req.body.captain_photo_url;
  if (captainPhotoUrl !== undefined && captainPhotoUrl !== null && captainPhotoUrl !== '') {
    const photo = String(captainPhotoUrl).trim();
    if (!/^https?:\/\//.test(photo) && !photo.startsWith('/')) {
      return res.status(400).json({ ok: false, error: 'CAPTAIN_PHOTO_URL_INVALID', message: '队长形象照地址不正确' });
    }
  }
  await query(
    'UPDATE teams SET slogan = COALESCE(?, slogan), captain_photo_url = CASE WHEN ? = 1 THEN ? ELSE captain_photo_url END WHERE id = ?',
    [req.body.slogan ?? null, captainPhotoUrl !== undefined ? 1 : 0, captainPhotoUrl === '' ? null : captainPhotoUrl ?? null, teamId]
  );
  const rows = await query('SELECT id, name, avatar_url AS avatarUrl, captain_photo_url AS captainPhotoUrl, slogan, bonus_pool AS bonusPool, monthly_product_limit AS monthlyProductLimit, (SELECT COUNT(*) FROM team_members WHERE team_id = teams.id) AS memberCount, active_count AS activeCount, ranking FROM teams WHERE id = ?', [teamId]);
  ok(res, rows[0]);
}));

app.patch('/api/captain/teams/:id/rewards', asyncRoute(async (req, res) => {
  const user = await requireAuth(req, ['captain', 'admin']);
  const teamId = Number(req.params.id);
  const teams = await query('SELECT * FROM teams WHERE id = ? AND (leader_user_id = ? OR ? = "admin") LIMIT 1', [teamId, user.id, user.role]);
  if (!teams[0]) return res.status(404).json({ ok: false, error: 'TEAM_NOT_FOUND' });
  const hasMonthlyProductLimit = req.body.monthlyProductLimit !== undefined && req.body.monthlyProductLimit !== null && req.body.monthlyProductLimit !== '';
  const monthlyProductLimit = hasMonthlyProductLimit
    ? Math.min(
      MONTHLY_PRODUCT_LIMIT_MAX,
      Math.max(
        1,
        Number.isFinite(Number(req.body.monthlyProductLimit))
          ? Number(req.body.monthlyProductLimit)
          : MONTHLY_PRODUCT_LIMIT_DEFAULT
      )
    )
    : null;
  await query(
    'UPDATE teams SET bonus_pool = COALESCE(?, bonus_pool), monthly_product_limit = COALESCE(?, monthly_product_limit) WHERE id = ?',
    [req.body.bonusPool ?? null, monthlyProductLimit, teamId]
  );
  const rows = await query('SELECT id, name, slogan, bonus_pool AS bonusPool, monthly_product_limit AS monthlyProductLimit, (SELECT COUNT(*) FROM team_members WHERE team_id = teams.id) AS memberCount, active_count AS activeCount, ranking FROM teams WHERE id = ?', [teamId]);
  ok(res, rows[0]);
}));

app.get('/api/addresses', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  const rows = await query(`
    SELECT id, receiver_name AS receiverName, phone, province, city, district, detail,
           poi_name AS poiName, longitude, latitude, label, is_default AS isDefault
    FROM addresses
    WHERE user_id = ?
    ORDER BY is_default DESC, updated_at DESC, id DESC
  `, [user.id]);
  ok(res, rows);
}));

app.post('/api/addresses', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  const data = cleanAddressPayload(req.body);
  const invalid = validateAddressPayload(data);
  if (invalid) return res.status(400).json({ ok: false, ...invalid });
  const result = await query(`
    INSERT INTO addresses
      (user_id, receiver_name, phone, province, city, district, detail, poi_name, longitude, latitude, label, is_default)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
  `, [
    user.id,
    data.receiverName,
    data.phone,
    data.province,
    data.city,
    data.district,
    data.detail,
    data.poiName,
    data.longitude,
    data.latitude,
    data.label,
    data.isDefault ? 1 : 0
  ]);
  if (data.isDefault) {
    await query('UPDATE addresses SET is_default = 0 WHERE user_id = ? AND id <> ?', [user.id, result.insertId]);
  }
  ok(res, { id: result.insertId });
}));

app.patch('/api/addresses/:id', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  const id = Number(req.params.id);
  if (!Number.isFinite(id) || id <= 0) return res.status(400).json({ ok: false, error: 'ADDRESS_ID_INVALID' });
  const data = cleanAddressPayload(req.body);
  const invalid = validateAddressPayload(data);
  if (invalid) return res.status(400).json({ ok: false, ...invalid });
  const result = await query(
    `UPDATE addresses
     SET receiver_name = ?, phone = ?, province = ?, city = ?, district = ?, detail = ?,
         poi_name = ?, longitude = ?, latitude = ?, label = ?, is_default = ?
     WHERE id = ? AND user_id = ?`,
    [
      data.receiverName,
      data.phone,
      data.province,
      data.city,
      data.district,
      data.detail,
      data.poiName,
      data.longitude,
      data.latitude,
      data.label,
      data.isDefault ? 1 : 0,
      id,
      user.id
    ]
  );
  if (result.affectedRows === 0) return res.status(404).json({ ok: false, error: 'ADDRESS_NOT_FOUND', message: '收货地址不存在' });
  if (data.isDefault) {
    await query('UPDATE addresses SET is_default = 0 WHERE user_id = ? AND id <> ?', [user.id, id]);
  }
  const rows = await query(
    `SELECT id, receiver_name AS receiverName, phone, province, city, district, detail,
            poi_name AS poiName, longitude, latitude, label, is_default AS isDefault
     FROM addresses
     WHERE id = ? AND user_id = ?
     LIMIT 1`,
    [id, user.id]
  );
  ok(res, rows[0]);
}));

app.patch('/api/addresses/:id/default', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  const id = Number(req.params.id);
  await query('UPDATE addresses SET is_default = 0 WHERE user_id = ?', [user.id]);
  await query('UPDATE addresses SET is_default = 1 WHERE user_id = ? AND id = ?', [user.id, id]);
  ok(res, { id, isDefault: true });
}));

async function buildSouvenirEligibility(userId, souvenirId = 0) {
  await ensureSouvenirStatusColumn();
  const souvenirRows = await query(`
    SELECT s.id, s.team_id AS teamId, s.name, s.image_url AS imageUrl, s.quota_total AS quotaTotal,
           s.quota_left AS quotaLeft, s.description, s.status, t.name AS teamName
    FROM souvenirs s
    JOIN teams t ON t.id = s.team_id
    WHERE s.status = 'active'
      ${souvenirId ? 'AND s.id = ?' : ''}
    ORDER BY s.id DESC
    LIMIT 1
  `, souvenirId ? [souvenirId] : []);
  const souvenir = souvenirRows[0] || null;
  if (!souvenir) {
    return { souvenir: null, eligible: false, requirements: [], claim: null };
  }

  const [memberRows, feedbackRows, proofRows, addressRows, claimRows] = await Promise.all([
    query('SELECT role FROM team_members WHERE user_id = ? AND team_id = ? LIMIT 1', [userId, souvenir.teamId]),
    query(`
      SELECT COUNT(*) AS count
      FROM product_feedback f
      JOIN products p ON p.id = f.product_id
      WHERE f.user_id = ? AND p.current_team_id = ? AND f.status = 'approved'
    `, [userId, souvenir.teamId]),
    query(`
      SELECT COUNT(*) AS count
      FROM proof_uploads u
      LEFT JOIN products p ON p.id = u.product_id
      WHERE u.user_id = ?
        AND (u.product_id IS NULL OR p.current_team_id = ?)
        AND u.status = 'approved'
    `, [userId, souvenir.teamId]),
    query(`
      SELECT id, receiver_name AS receiverName, phone, province, city, district, detail,
             poi_name AS poiName, label, is_default AS isDefault
      FROM addresses
      WHERE user_id = ?
      ORDER BY is_default DESC, updated_at DESC, id ASC
      LIMIT 1
    `, [userId]),
    query(`
      SELECT id, status
      FROM souvenir_claims
      WHERE user_id = ? AND souvenir_id = ? AND status IN ('submitted', 'approved', 'shipped')
      ORDER BY id DESC
      LIMIT 1
    `, [userId, souvenir.id])
  ]);

  const requirements = [
    {
      key: 'team_member',
      label: `已加入${souvenir.teamName}`,
      met: Boolean(memberRows[0]),
      actionText: '去加入',
      actionUrl: '/pages/team/index'
    },
    {
      key: 'approved_feedback',
      label: '提交真实反馈并通过审核',
      met: Number(feedbackRows[0]?.count || 0) > 0,
      actionText: '去反馈',
      actionUrl: '/pages/feedback/index'
    },
    {
      key: 'proof_upload',
      label: '实拍或购物截图已通过审核',
      met: Number(proofRows[0]?.count || 0) > 0,
      actionText: '去上传',
      actionUrl: '/pages/upload/index'
    },
    {
      key: 'address',
      label: '已填写收货地址',
      met: Boolean(addressRows[0]),
      actionText: '去填写',
      actionUrl: '/pages/souvenir/index?focus=address'
    },
    {
      key: 'quota',
      label: '纪念品还有剩余名额',
      met: Number(souvenir.quotaLeft || 0) > 0
    },
    {
      key: 'not_claimed',
      label: '本期纪念品未重复领取',
      met: !claimRows[0]
    }
  ];

  return {
    souvenir,
    eligible: requirements.every((item) => item.met),
    requirements,
    claim: claimRows[0] || null,
    defaultAddressId: addressRows[0]?.id || null,
    defaultAddress: addressRows[0] || null
  };
}

app.get('/api/souvenir/current', asyncRoute(async (req, res) => {
  await ensureSouvenirStatusColumn();
  const teamId = Number(req.query.teamId || 0);
  const teamFilter = Number.isFinite(teamId) && teamId > 0 ? 'AND s.team_id = ?' : '';
  const rows = await query(`
    SELECT s.id, s.team_id AS teamId, s.name, s.image_url AS imageUrl, s.quota_total AS quotaTotal,
           s.quota_left AS quotaLeft, s.description, s.status, t.name AS teamName
    FROM souvenirs s
    JOIN teams t ON t.id = s.team_id
    WHERE s.status = 'active'
      ${teamFilter}
    ORDER BY s.id DESC
    LIMIT 1
  `, teamFilter ? [teamId] : []);
  ok(res, rows[0] || null);
}));

app.get('/api/souvenir/eligibility', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  const souvenirId = Number(req.query.souvenirId || 0);
  ok(res, await buildSouvenirEligibility(user.id, souvenirId));
}));

app.post('/api/souvenir/claims', asyncRoute(async (req, res) => {
  const user = await requireAuth(req);
  const userId = user.id;
  const souvenirId = Number(req.body.souvenirId || 1);
  const eligibility = await buildSouvenirEligibility(userId, souvenirId);
  if (!eligibility.eligible) {
    const unmetRequirements = eligibility.requirements.filter((item) => !item.met);
    return res.status(400).json({
      ok: false,
      error: 'SOUVENIR_NOT_ELIGIBLE',
      message: '还不符合纪念品领取条件',
      unmetRequirements,
      nextAction: unmetRequirements[0] || null,
      data: eligibility
    });
  }

  const addressId = Number(req.body.addressId || eligibility.defaultAddressId);
  if (!addressId) return res.status(400).json({ ok: false, error: 'ADDRESS_REQUIRED' });

  const conn = await pool.getConnection();
  try {
    await conn.beginTransaction();
    const [[souvenir]] = await conn.execute(
      "SELECT id, quota_left AS quotaLeft, status FROM souvenirs WHERE id = ? AND status = 'active' FOR UPDATE",
      [souvenirId]
    );
    if (!souvenir) {
      await conn.rollback();
      return res.status(404).json({ ok: false, error: 'SOUVENIR_NOT_FOUND', message: '纪念品不存在' });
    }

    const [[activeClaim]] = await conn.execute(
      `SELECT id, status
       FROM souvenir_claims
       WHERE user_id = ? AND souvenir_id = ? AND status IN ('submitted', 'approved', 'shipped')
       ORDER BY id DESC
       LIMIT 1
       FOR UPDATE`,
      [userId, souvenirId]
    );
    if (activeClaim) {
      await conn.rollback();
      const latestEligibility = await buildSouvenirEligibility(userId, souvenirId);
      return res.status(400).json({
        ok: false,
        error: 'SOUVENIR_ALREADY_CLAIMED',
        message: '你已提交过本期纪念品领取申请',
        data: latestEligibility
      });
    }

    if (Number(souvenir.quotaLeft || 0) <= 0) {
      await conn.rollback();
      const latestEligibility = await buildSouvenirEligibility(userId, souvenirId);
      return res.status(400).json({
        ok: false,
        error: 'SOUVENIR_NOT_ELIGIBLE',
        message: '纪念品名额已满',
        data: latestEligibility
      });
    }

    const [[address]] = await conn.execute(
      'SELECT id FROM addresses WHERE id = ? AND user_id = ? LIMIT 1',
      [addressId, userId]
    );
    if (!address) {
      await conn.rollback();
      return res.status(400).json({ ok: false, error: 'ADDRESS_INVALID', message: '请先填写有效收货地址' });
    }

    const [result] = await conn.execute(
      `INSERT INTO souvenir_claims (user_id, souvenir_id, address_id, status)
       VALUES (?, ?, ?, 'submitted')`,
      [userId, souvenirId, addressId]
    );
    await conn.execute('UPDATE souvenirs SET quota_left = quota_left - 1 WHERE id = ? AND quota_left > 0', [souvenirId]);
    await conn.commit();
    ok(res, { id: result.insertId, status: 'submitted' });
  } catch (error) {
    await conn.rollback();
    throw error;
  } finally {
    conn.release();
  }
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
    message: status >= 500 ? '服务器开小差了，请稍后再试' : (err.publicMessage || err.message)
  });
});

app.listen(port, host, () => {
  console.log(`kanzhong-dui-api listening at http://${host}:${port}`);
});
