import fs from 'node:fs/promises'
import path from 'node:path'
import dotenv from 'dotenv'

dotenv.config()

const rootDir = process.cwd()
const manifestPath = path.resolve(rootDir, 'src/manifest.json')
const appId = process.env.VITE_DUI_WECHAT_APPID || ''

if (!appId || appId === 'replace-with-wechat-appid') {
  console.log('skip sync manifest: VITE_DUI_WECHAT_APPID is empty or placeholder')
  process.exit(0)
}

try {
  const raw = await fs.readFile(manifestPath, 'utf8')
  const manifest = JSON.parse(raw)

  if (!manifest['mp-weixin']) {
    manifest['mp-weixin'] = {}
  }

  if (manifest['mp-weixin'].appid === appId) {
    console.log('manifest already synced')
    process.exit(0)
  }

  manifest['mp-weixin'].appid = appId
  await fs.writeFile(manifestPath, `${JSON.stringify(manifest, null, 2)}\n`, 'utf8')
  console.log(`manifest synced: mp-weixin appid -> ${appId}`)
} catch (error) {
  console.error('failed to sync manifest', error?.message || error)
  process.exit(1)
}
