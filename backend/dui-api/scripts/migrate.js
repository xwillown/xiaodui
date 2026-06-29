import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import crypto from 'node:crypto';
import mysql from 'mysql2/promise';
import dotenv from 'dotenv';

dotenv.config();

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(__dirname, '..');
const dbName = process.env.DB_NAME;

function quoteIdentifier(value) {
  return `\`${String(value).replaceAll('`', '``')}\``;
}

function statements(file) {
  return fs.readFileSync(path.join(root, 'sql', file), 'utf8')
    .split(/;\s*(?:\r?\n|$)/)
    .map((statement) => statement.trim())
    .filter(Boolean);
}

function hashPassword(password) {
  const salt = crypto.randomBytes(16).toString('hex');
  const hash = crypto.pbkdf2Sync(String(password), salt, 120000, 32, 'sha256').toString('hex');
  return `pbkdf2_sha256$120000$${salt}$${hash}`;
}

async function columnExists(db, table, column) {
  const [rows] = await db.query(
    `SELECT 1 FROM information_schema.COLUMNS WHERE TABLE_SCHEMA = ? AND TABLE_NAME = ? AND COLUMN_NAME = ? LIMIT 1`,
    [dbName, table, column]
  );
  return rows.length > 0;
}

async function indexExists(db, table, indexName) {
  const [rows] = await db.query(
    `SELECT 1 FROM information_schema.STATISTICS WHERE TABLE_SCHEMA = ? AND TABLE_NAME = ? AND INDEX_NAME = ? LIMIT 1`,
    [dbName, table, indexName]
  );
  return rows.length > 0;
}

async function tableExists(db, table) {
  const [rows] = await db.query(
    `SELECT 1 FROM information_schema.TABLES WHERE TABLE_SCHEMA = ? AND TABLE_NAME = ? LIMIT 1`,
    [dbName, table]
  );
  return rows.length > 0;
}

async function tableHasRows(db, table) {
  if (!(await tableExists(db, table))) return false;
  const [[row]] = await db.query(`SELECT COUNT(*) AS count FROM ${quoteIdentifier(table)}`);
  return Number(row?.count || 0) > 0;
}

async function addColumn(db, table, column, ddl) {
  if ((await tableExists(db, table)) && !(await columnExists(db, table, column))) {
    await db.query(`ALTER TABLE ${quoteIdentifier(table)} ADD COLUMN ${ddl}`);
  }
}

async function addIndex(db, table, indexName, ddl) {
  if ((await tableExists(db, table)) && !(await indexExists(db, table, indexName))) {
    await db.query(`ALTER TABLE ${quoteIdentifier(table)} ADD ${ddl}`);
  }
}

async function migrateExistingTables(db) {
  await addColumn(db, 'users', 'password_hash', 'password_hash VARCHAR(255) DEFAULT NULL AFTER phone');
  await addColumn(db, 'users', 'member_level_id', 'member_level_id BIGINT DEFAULT NULL AFTER role');
  await addColumn(db, 'users', 'status', "status VARCHAR(32) NOT NULL DEFAULT 'active' AFTER member_level_id");
  await addColumn(db, 'users', 'last_login_at', 'last_login_at TIMESTAMP NULL DEFAULT NULL AFTER status');
  await addIndex(db, 'users', 'idx_users_role', 'INDEX idx_users_role (role)');
  await addIndex(db, 'users', 'idx_users_level', 'INDEX idx_users_level (member_level_id)');
  await addColumn(db, 'teams', 'avatar_url', 'avatar_url VARCHAR(500) DEFAULT NULL AFTER name');
  await addColumn(db, 'product_feedback', 'proof_urls', 'proof_urls JSON DEFAULT NULL AFTER image_urls');
  await addColumn(db, 'product_feedback', 'review_note', 'review_note VARCHAR(500) DEFAULT NULL AFTER status');
  await addColumn(db, 'product_feedback', 'reviewed_by', 'reviewed_by BIGINT DEFAULT NULL AFTER review_note');
  await addColumn(db, 'product_feedback', 'reviewed_at', 'reviewed_at TIMESTAMP NULL DEFAULT NULL AFTER reviewed_by');
  await addIndex(db, 'product_feedback', 'idx_feedback_status', 'INDEX idx_feedback_status (status)');
  await addColumn(db, 'certificates', 'team_id', 'team_id BIGINT DEFAULT NULL AFTER user_id');
  await addColumn(db, 'certificates', 'description', 'description VARCHAR(255) DEFAULT NULL AFTER title');
  await addColumn(db, 'certificates', 'issued_at', 'issued_at TIMESTAMP NULL DEFAULT NULL AFTER status');
  await addColumn(db, 'products', 'is_featured', 'is_featured TINYINT(1) NOT NULL DEFAULT 1 AFTER status');
  if (await tableExists(db, 'auth_sessions')) {
    await db.query('ALTER TABLE auth_sessions MODIFY expires_at DATETIME NOT NULL');
  }
  await db.query(`
    CREATE TABLE IF NOT EXISTS app_settings (
      setting_key VARCHAR(80) PRIMARY KEY,
      setting_value VARCHAR(500) NOT NULL,
      updated_by BIGINT DEFAULT NULL,
      updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
  `);
  await db.query(`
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
  await db.query(`
    INSERT INTO app_settings (setting_key, setting_value)
    VALUES ('image_compression_quality', '50')
    ON DUPLICATE KEY UPDATE setting_value = setting_value
  `);
}

async function seedAuth(db) {
  const levels = [
    ['bronze', '体验会员', 0, ['可加入小队', '可提交真实反馈', '可领取基础证书'], 1],
    ['silver', '银牌会员', 100, ['优先参与活动产品', '解锁更多证书样式', '纪念品领取提醒'], 2],
    ['gold', '金牌会员', 300, ['优先审核反馈', '专属纪念品资格', '小队榜单加权展示'], 3],
    ['captain', '队长', 0, ['管理小队', '审核推荐与反馈', '配置活动产品'], 10],
    ['admin', '管理员', 0, ['管理邀请码', '管理账号角色', '查看全局数据'], 99]
  ];

  for (const [code, name, minPoints, benefits, sortOrder] of levels) {
    await db.query(
      `INSERT INTO member_levels (code, name, min_points, benefits, sort_order)
       VALUES (?, ?, ?, CAST(? AS JSON), ?)
       ON DUPLICATE KEY UPDATE name = VALUES(name), min_points = VALUES(min_points), benefits = VALUES(benefits), sort_order = VALUES(sort_order)`,
      [code, name, minPoints, JSON.stringify(benefits), sortOrder]
    );
  }

  const [[adminLevel]] = await db.query('SELECT id FROM member_levels WHERE code = ? LIMIT 1', ['admin']);
  const [[captainLevel]] = await db.query('SELECT id FROM member_levels WHERE code = ? LIMIT 1', ['captain']);
  const [[memberLevel]] = await db.query('SELECT id FROM member_levels WHERE code = ? LIMIT 1', ['bronze']);

  const accounts = [
    [
      1,
      process.env.DEFAULT_CAPTAIN_NICKNAME || '示例队长',
      process.env.DEFAULT_CAPTAIN_USERNAME || 'captain',
      'captain',
      captainLevel.id,
      process.env.DEFAULT_CAPTAIN_PASSWORD || 'ChangeCaptain123'
    ],
    [
      2,
      process.env.DEFAULT_ADMIN_NICKNAME || '平台管理员',
      process.env.DEFAULT_ADMIN_USERNAME || 'admin',
      'admin',
      adminLevel.id,
      process.env.DEFAULT_ADMIN_PASSWORD || 'ChangeAdmin123'
    ],
    [
      3,
      process.env.DEFAULT_MEMBER_NICKNAME || '体验会员',
      process.env.DEFAULT_MEMBER_USERNAME || 'member',
      'member',
      memberLevel.id,
      process.env.DEFAULT_MEMBER_PASSWORD || 'ChangeMember123'
    ]
  ];

  for (const [id, nickname, phone, role, levelId, password] of accounts) {
    const passwordHash = hashPassword(password);
    await db.query(
      `INSERT INTO users (id, nickname, phone, password_hash, avatar_url, role, member_level_id, status)
       VALUES (?, ?, ?, ?, '', ?, ?, 'active')
       ON DUPLICATE KEY UPDATE nickname = VALUES(nickname), phone = VALUES(phone), role = VALUES(role), member_level_id = VALUES(member_level_id), status = 'active'`,
      [id, nickname, phone, passwordHash, role, levelId]
    );
    await db.query(
      `UPDATE users SET password_hash = COALESCE(password_hash, ?) WHERE id = ?`,
      [passwordHash, id]
    );
  }

  const invites = [
    ['ADMIN2026', 'admin', adminLevel.id, null, 3, 2, '管理员邀请码'],
    ['CAPTAIN2026', 'captain', captainLevel.id, 1, 50, 2, '队长邀请码'],
    ['MEMBER2026', 'member', memberLevel.id, null, 1000, 2, '普通会员邀请码']
  ];

  for (const [code, role, levelId, teamId, maxUses, createdBy, note] of invites) {
    await db.query(
      `INSERT INTO invite_codes (code, role, member_level_id, team_id, max_uses, status, created_by, note)
       VALUES (?, ?, ?, ?, ?, 'active', ?, ?)
       ON DUPLICATE KEY UPDATE role = VALUES(role), member_level_id = VALUES(member_level_id), team_id = VALUES(team_id), max_uses = VALUES(max_uses), status = 'active', note = VALUES(note)`,
      [code, role, levelId, teamId, maxUses, createdBy, note]
    );
  }
}

async function run() {
  const server = await mysql.createConnection({
    host: process.env.DB_HOST,
    port: Number(process.env.DB_PORT || 3306),
    user: process.env.DB_USER,
    password: process.env.DB_PASSWORD,
    charset: 'UTF8MB4_UNICODE_CI',
    multipleStatements: false
  });

  await server.query(`CREATE DATABASE IF NOT EXISTS ${quoteIdentifier(dbName)} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci`);
  await server.end();

  const db = await mysql.createConnection({
    host: process.env.DB_HOST,
    port: Number(process.env.DB_PORT || 3306),
    user: process.env.DB_USER,
    password: process.env.DB_PASSWORD,
    database: dbName,
    charset: 'UTF8MB4_UNICODE_CI',
    multipleStatements: false
  });

  await db.query('SET NAMES utf8mb4 COLLATE utf8mb4_unicode_ci');

  for (const sql of statements('schema.sql')) {
    await db.query(sql);
  }

  await migrateExistingTables(db);

  if (!(await tableHasRows(db, 'teams'))) {
    for (const sql of statements('seed.sql')) {
      await db.query(sql);
    }
  }

  await seedAuth(db);

  await db.end();
  console.log(`Database ${dbName} is ready.`);
}

run().catch((error) => {
  console.error(error);
  process.exit(1);
});
