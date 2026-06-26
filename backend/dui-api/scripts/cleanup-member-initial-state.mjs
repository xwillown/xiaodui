import 'dotenv/config';
import mysql from 'mysql2/promise';

const phone = process.argv[2];

if (!phone) {
  console.error('Usage: node scripts/cleanup-member-initial-state.mjs <phone>');
  process.exit(1);
}

const db = await mysql.createConnection({
  host: process.env.DB_HOST,
  port: Number(process.env.DB_PORT || 3306),
  user: process.env.DB_USER,
  password: process.env.DB_PASSWORD,
  database: process.env.DB_NAME,
  charset: 'utf8mb4'
});

const [users] = await db.query(
  'SELECT id, phone, nickname, role FROM users WHERE phone = ? LIMIT 1',
  [phone]
);

const result = {
  user: users[0] || null,
  deleted: { teamMemberships: 0, certificates: 0, claims: 0 },
  invite: null
};

if (users[0]) {
  const userId = users[0].id;
  const [memberships] = await db.query(
    "DELETE FROM team_members WHERE user_id = ? AND role = 'member' AND contribution = 0 AND active_products = 0",
    [userId]
  );
  const [certificates] = await db.query(
    "DELETE FROM certificates WHERE user_id = ? AND status <> 'issued'",
    [userId]
  );
  const [claims] = await db.query(
    "DELETE FROM souvenir_claims WHERE user_id = ? AND status IN ('pending', 'submitted')",
    [userId]
  );
  result.deleted = {
    teamMemberships: memberships.affectedRows,
    certificates: certificates.affectedRows,
    claims: claims.affectedRows
  };
}

const [invites] = await db.query(
  'SELECT code, team_id AS teamId, used_count AS usedCount FROM invite_codes WHERE code = ? LIMIT 1',
  ['MEMBER2026']
);
result.invite = invites[0] || null;

console.log(JSON.stringify(result, null, 2));
await db.end();
