const host = process.env.HEALTH_HOST || '127.0.0.1'
const port = Number(process.env.PORT || 8118)
const base = `http://${host}:${port}`
const timeoutMs = Number(process.env.HEALTH_TIMEOUT_MS || 60000)

async function checkHealth() {
  const url = `${base}/api/health`
  const controller = new AbortController()
  const timer = setTimeout(() => controller.abort(), timeoutMs)

  try {
    const response = await fetch(url, { signal: controller.signal })
    if (!response.ok) {
      const text = await response.text().catch(() => '')
      console.error(`健康检查失败: ${response.status} ${response.statusText}`)
      if (text) console.error(`返回: ${text.slice(0, 200)}`)
      process.exit(1)
    }
    console.log(`健康检查通过: ${url}`)
  } catch (error) {
    console.error('健康检查请求失败:', error?.message || error)
    process.exit(1)
  } finally {
    clearTimeout(timer)
  }
}

checkHealth().catch((error) => {
  console.error(error?.message || error)
  process.exit(1)
})
