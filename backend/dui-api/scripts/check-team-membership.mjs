import 'dotenv/config';
import mysql from 'mysql2/promise';

const userId = Number(process.argv[2]);
const teamId = Number(process.argv[3]);

if (!userId || !teamId) {
  console.error('Usage: node scripts/check-team-membership.mjs <userId> <teamId>');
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

const [rows] = await db.query(
  `SELECT tm.user_id AS userId, u.phone, tm.team_id AS teamId, t.name AS teamName,
          tm.role, tm.contribution, tm.joined_at AS joinedAt
   FROM team_members tm
   JOIN users u ON u.id = tm.user_id
   JOIN teams t ON t.id = tm.team_id
   WHERE tm.user_id = ? AND tm.team_id = ?
   LIMIT 1`,
  [userId, teamId]
);

console.log(JSON.stringify(rows[0] || null, null, 2));
await db.end();
