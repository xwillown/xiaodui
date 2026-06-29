import fs from 'node:fs'
import path from 'node:path'
import dotenv from 'dotenv'

dotenv.config()

const cwd = process.cwd()
const envFiles = [
  path.join(cwd, '.env'),
  path.join(cwd, '..', '.env'),
  path.join(cwd, '.env.example'),
  path.join(cwd, '..', '.env.example')
]

for (const file of envFiles) {
  if (fs.existsSync(file)) {
    dotenv.config({ path: file, override: false })
  }
}

const required = [
  { key: 'DB_HOST', desc: '数据库地址' },
  { key: 'DB_NAME', desc: '数据库名' },
  { key: 'DB_USER', desc: '数据库用户名' },
  { key: 'DB_PASSWORD', desc: '数据库密码' },
  { key: 'PORT', desc: '服务端口' }
]

const issues = []
for (const { key, desc } of required) {
  const value = String(process.env[key] || '').trim()
  if (!value) {
    issues.push(`缺少 ${key}（${desc}）`)
    continue
  }
  if (value.toLowerCase().includes('replace-with') || value === 'your-db-password') {
    issues.push(`${key} 仍是占位值（${value}）`)
  }
}

if (issues.length) {
  console.error('启动前置检查未通过:')
  for (const issue of issues) {
    console.error(`- ${issue}`)
  }
  process.exit(1)
}

console.log('环境变量检查通过')
