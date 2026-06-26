import 'dotenv/config';
import mysql from 'mysql2/promise';

const teamId = Number(process.argv[2]);

if (!teamId) {
  console.error('Usage: node scripts/delete-team.mjs <teamId>');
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

await db.beginTransaction();
try {
  const [teams] = await db.query('SELECT id, name FROM teams WHERE id = ? LIMIT 1', [teamId]);
  if (!teams[0]) {
    console.log(JSON.stringify({ deleted: false, reason: 'TEAM_NOT_FOUND' }));
  } else {
    await db.query('DELETE FROM team_members WHERE team_id = ?', [teamId]);
    await db.query('DELETE FROM teams WHERE id = ?', [teamId]);
    console.log(JSON.stringify({ deleted: true, team: teams[0] }));
  }
  await db.commit();
} catch (error) {
  await db.rollback();
  throw error;
} finally {
  await db.end();
}
