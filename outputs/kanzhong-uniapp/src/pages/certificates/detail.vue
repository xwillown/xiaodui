<template>
  <view class="certificate-page">
    <view class="topbar">
      <button @tap="goBack()">返回</button>
      <text>我的证书</text>
      <view />
    </view>

    <view v-if="loading" class="loading">正在生成证书...</view>
    <view v-else-if="!cert" class="loading">没有查询到证书</view>
    <view v-else class="panel">
      <view class="certificate-sheet">
        <view class="paper">
          <view class="frame">
            <view class="corner tl" />
            <view class="corner tr" />
            <view class="corner bl" />
            <view class="corner br" />
            <view v-if="certificatePhoto" class="person-fusion">
              <image :src="certificatePhoto" mode="aspectFill" />
            </view>
            <view class="crown">♛</view>
            <text class="title">荣誉证书</text>
            <text class="en">CERTIFICATE OF HONOR</text>
            <view class="line-mark"><i /><text>◇</text><i /></view>
            <text class="grant">{{ cert.teamName || '看中小队' }}授予</text>
            <text class="recipient">{{ cert.recipientName || '体验官' }}</text>
            <text class="award">{{ cert.awardTitle || `${year}年度品质生活 荣誉体验官` }}</text>
            <text class="desc">{{ cert.description || '你的反馈是我们最大的鼓励，从此我们都是一家人。' }}</text>
            <view class="line-mark small"><i /><text>◇</text><i /></view>
            <text class="category">产品分类：{{ cert.categoryText || cert.productName || '品质生活' }}</text>
            <text class="time">时间：{{ formatDateTime(cert.issuedAt) }}</text>
            <text class="number">证书编号：{{ cert.certificateNo || '待生成' }}（可查询核对）</text>
            <text class="version">第 {{ cert.version || 1 }} 版</text>
          </view>
        </view>
      </view>
      <text class="hint">点击下方按钮可保存这张证书图。</text>
      <view class="actions">
        <button class="soft" @tap="goList()">返回证书列表</button>
        <button class="primary" @tap="saveCertificate()">保存下载证书</button>
        <button class="dark" @tap="goProduct()">查看产品</button>
      </view>
      <canvas class="save-canvas" canvas-id="certificateCanvas" id="certificateCanvas" />
    </view>
  </view>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { onLoad } from '@dcloudio/uni-app'
import { getCertificateDetail, verifyCertificate, type Certificate } from '../../api/dui'
import { ApiError } from '../../api/request'
import { normalizeImageUrl, requireLogin, toast } from '../../utils/nativeData'

const cert = ref<Certificate | null>(null)
const certId = ref(0)
const verifyNo = ref('')
const loading = ref(true)
const year = new Date().getFullYear()

const certificatePhoto = computed(() => normalizeImageUrl(cert.value?.captainPhotoUrl || cert.value?.personalPhotoUrl || ''))

onLoad((query) => {
  certId.value = Number(query?.id || 0)
  verifyNo.value = String(query?.no || '')
  load()
})

async function load() {
  loading.value = true
  try {
    cert.value = verifyNo.value ? await verifyCertificate(verifyNo.value) : await getCertificateDetail(certId.value)
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin('/pages/certificates/index')
    else toast(error instanceof ApiError && error.message ? error.message : '证书加载失败')
  } finally {
    loading.value = false
  }
}

function formatDateTime(value?: string) {
  const date = value ? new Date(value) : new Date()
  if (Number.isNaN(date.getTime())) return value || ''
  const pad = (num: number) => String(num).padStart(2, '0')
  return `${date.getFullYear()}年${pad(date.getMonth() + 1)}月${pad(date.getDate())}日 ${pad(date.getHours())}:${pad(date.getMinutes())}:${pad(date.getSeconds())}`
}

function escapeXml(value?: string | number) {
  return String(value ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
}

function certificateSvg() {
  const c = cert.value
  if (!c) return ''
  const photo = certificatePhoto.value
  const issued = formatDateTime(c.issuedAt)
  const recipient = c.recipientName || '体验官'
  const award = c.awardTitle || `${year}年度品质生活 荣誉体验官`
  const category = c.categoryText || c.productName || '品质生活'
  const no = c.certificateNo || ''
  const version = c.version || 1
  return `<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1030" viewBox="0 0 1600 1030">
<defs>
<linearGradient id="paper" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fffdf8"/><stop offset="1" stop-color="#fff8ec"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c9a24d"/><stop offset="1" stop-color="#f0d78b"/></linearGradient>
</defs>
<rect width="1600" height="1030" fill="#f4f6fa"/>
<rect x="70" y="70" width="1460" height="890" rx="36" fill="#fff" stroke="#ecd9a6" stroke-width="2"/>
<rect x="130" y="130" width="1340" height="770" fill="url(#paper)" stroke="#c9a24d" stroke-width="3"/>
<rect x="152" y="152" width="1296" height="726" fill="none" stroke="#d5bd77" stroke-width="2"/>
${photo ? `<image href="${escapeXml(photo)}" x="1040" y="280" width="360" height="520" opacity="0.18" preserveAspectRatio="xMidYMid slice"/>` : ''}
<text x="800" y="270" text-anchor="middle" font-size="82" fill="#0d182b" font-weight="700">荣 誉 证 书</text>
<text x="800" y="320" text-anchor="middle" font-size="28" fill="#aa9360" font-weight="700" letter-spacing="9">CERTIFICATE OF HONOR</text>
<text x="800" y="425" text-anchor="middle" font-size="28" fill="#1d2738">${escapeXml(c.teamName || '看中小队')}授予</text>
<text x="800" y="505" text-anchor="middle" font-size="70" fill="#101a2d" font-weight="800">${escapeXml(recipient)}</text>
<text x="800" y="585" text-anchor="middle" font-size="44" fill="#9a803b" font-weight="800">${escapeXml(award)}</text>
<text x="800" y="650" text-anchor="middle" font-size="30" fill="#555">${escapeXml(c.description || '你的反馈是我们最大的鼓励，从此我们都是一家人。')}</text>
<text x="800" y="730" text-anchor="middle" font-size="32" fill="#101a2d" font-weight="800">产品分类：${escapeXml(category)}</text>
<text x="800" y="820" text-anchor="middle" font-size="26" fill="#666">时间：${escapeXml(issued)}</text>
<text x="800" y="865" text-anchor="middle" font-size="24" fill="#666">证书编号：${escapeXml(no)}（可查询核对）</text>
<text x="1390" y="850" text-anchor="end" font-size="28" fill="#555">第 ${escapeXml(version)} 版</text>
</svg>`
}

function saveCertificate() {
  if (!cert.value) return
  // #ifdef H5
  const svg = certificateSvg()
  const blob = new Blob([svg], { type: 'image/svg+xml;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const link = document.createElement('a')
  link.href = url
  link.download = `${cert.value.certificateNo || 'certificate'}.svg`
  document.body.appendChild(link)
  link.click()
  document.body.removeChild(link)
  URL.revokeObjectURL(url)
  toast('证书已下载')
  // #endif
  // #ifndef H5
  saveMiniCertificate()
  // #endif
}

// #ifndef H5
function drawWrappedText(ctx: any, text: string, x: number, y: number, maxWidth: number, lineHeight: number, maxLines = 2) {
  const chars = String(text || '').split('')
  const lines: string[] = []
  let line = ''
  chars.forEach((char) => {
    const next = line + char
    if (ctx.measureText(next).width > maxWidth && line) {
      lines.push(line)
      line = char
    } else {
      line = next
    }
  })
  if (line) lines.push(line)
  lines.slice(0, maxLines).forEach((item, index) => ctx.fillText(item, x, y + index * lineHeight))
}

function drawCertificateCanvas(photoPath = '') {
  const c = cert.value
  if (!c) return
  const ctx = uni.createCanvasContext('certificateCanvas')
  ctx.setFillStyle('#f4f6fa')
  ctx.fillRect(0, 0, 1200, 780)
  ctx.setFillStyle('#fffdf8')
  ctx.setStrokeStyle('#ecd9a6')
  ctx.setLineWidth(2)
  ctx.fillRect(40, 40, 1120, 700)
  ctx.strokeRect(40, 40, 1120, 700)
  ctx.setStrokeStyle('#c9a24d')
  ctx.setLineWidth(3)
  ctx.strokeRect(88, 88, 1024, 604)
  ctx.setStrokeStyle('#d5bd77')
  ctx.setLineWidth(1)
  ctx.strokeRect(106, 106, 988, 568)
  if (photoPath) {
    ctx.save()
    ctx.setGlobalAlpha?.(0.18)
    ctx.drawImage(photoPath, 780, 225, 270, 390)
    ctx.restore()
  }
  ctx.setTextAlign('center')
  ctx.setFillStyle('#c9a24d')
  ctx.setFontSize(58)
  ctx.fillText('♛', 600, 176)
  ctx.setFillStyle('#0d182b')
  ctx.setFontSize(62)
  ctx.fillText('荣 誉 证 书', 600, 250)
  ctx.setFillStyle('#aa9360')
  ctx.setFontSize(22)
  ctx.fillText('CERTIFICATE OF HONOR', 600, 292)
  ctx.setFillStyle('#1d2738')
  ctx.setFontSize(24)
  ctx.fillText(`${c.teamName || '看中小队'}授予`, 600, 370)
  ctx.setFillStyle('#101a2d')
  ctx.setFontSize(54)
  ctx.fillText(c.recipientName || '体验官', 600, 446)
  ctx.setFillStyle('#9a803b')
  ctx.setFontSize(34)
  ctx.fillText(c.awardTitle || `${year}年度品质生活 荣誉体验官`, 600, 512)
  ctx.setFillStyle('#555')
  ctx.setFontSize(24)
  drawWrappedText(ctx, c.description || '你的反馈是我们最大的鼓励，从此我们都是一家人。', 600, 562, 720, 32, 2)
  ctx.setFillStyle('#101a2d')
  ctx.setFontSize(28)
  ctx.fillText(`产品分类：${c.categoryText || c.productName || '品质生活'}`, 600, 632)
  ctx.setFillStyle('#666')
  ctx.setFontSize(22)
  ctx.fillText(`时间：${formatDateTime(c.issuedAt)}`, 600, 684)
  ctx.setFontSize(20)
  ctx.fillText(`证书编号：${c.certificateNo || '待生成'}（可查询核对）`, 600, 718)
  ctx.setTextAlign('right')
  ctx.setFontSize(24)
  ctx.fillText(`第 ${c.version || 1} 版`, 1070, 700)
  ctx.draw(false, () => {
    uni.canvasToTempFilePath({
      canvasId: 'certificateCanvas',
      success: (result) => {
        uni.saveImageToPhotosAlbum({
          filePath: result.tempFilePath,
          success: () => toast('证书已保存到相册'),
          fail: () => toast('保存失败，请检查相册权限')
        })
      },
      fail: () => toast('证书图片生成失败')
    })
  })
}

function saveMiniCertificate() {
  const photo = certificatePhoto.value
  if (!photo) {
    drawCertificateCanvas()
    return
  }
  uni.getImageInfo({
    src: photo,
    success: (result) => drawCertificateCanvas(result.path),
    fail: () => drawCertificateCanvas()
  })
}
// #endif

function goBack() {
  uni.navigateBack()
}

function goList() {
  uni.navigateTo({ url: '/pages/certificates/index' })
}

function goProduct() {
  const productId = cert.value?.sourceProductId || 0
  if (productId) uni.setStorageSync('kanzhongPendingProductId', productId)
  uni.switchTab({ url: '/pages/product/index' })
}
</script>

<style scoped>
.certificate-page {
  min-height: 100vh;
  padding: 24rpx 24rpx calc(42rpx + env(safe-area-inset-bottom));
  background: #f5f7fb;
  color: #111827;
  box-sizing: border-box;
}
.topbar { height: 72rpx; display: grid; grid-template-columns: 130rpx minmax(0, 1fr) 130rpx; align-items: center; }
.topbar button { height: 64rpx; padding: 0; background: transparent; color: #111827; font-size: 30rpx; font-weight: 950; text-align: left; }
.topbar text { text-align: center; font-size: 34rpx; font-weight: 950; }
.loading { margin-top: 80rpx; color: #6b7280; text-align: center; font-size: 28rpx; }
.panel { margin-top: 28rpx; padding: 32rpx; border-radius: 32rpx; background: #fff; box-shadow: 0 24rpx 70rpx rgba(16,24,40,.08); }
.certificate-sheet { padding: 34rpx; border-radius: 28rpx; border: 1rpx solid #ecd9a6; background: #fffdf8; }
.paper { position: relative; min-height: 620rpx; padding: 44rpx; background: linear-gradient(135deg, #fffdf8, #fff8ec); border: 2rpx solid #c9a24d; box-sizing: border-box; overflow: hidden; }
.frame { position: relative; min-height: 532rpx; border: 1rpx solid #d5bd77; display: flex; flex-direction: column; align-items: center; text-align: center; padding: 54rpx 40rpx 34rpx; box-sizing: border-box; overflow: hidden; }
.corner { position: absolute; width: 56rpx; height: 56rpx; border-color: #c9a24d; }
.tl { left: 0; top: 0; border-left: 4rpx solid; border-top: 4rpx solid; border-bottom-left-radius: 36rpx; }
.tr { right: 0; top: 0; border-right: 4rpx solid; border-top: 4rpx solid; border-bottom-right-radius: 36rpx; }
.bl { left: 0; bottom: 0; border-left: 4rpx solid; border-bottom: 4rpx solid; border-top-left-radius: 36rpx; }
.br { right: 0; bottom: 0; border-right: 4rpx solid; border-bottom: 4rpx solid; border-top-right-radius: 36rpx; }
.person-fusion { position: absolute; right: 10rpx; top: 130rpx; width: 260rpx; height: 360rpx; opacity: .16; }
.person-fusion image { width: 100%; height: 100%; }
.crown { color: #c9a24d; font-size: 64rpx; line-height: 1; }
.title { margin-top: 18rpx; color: #0d182b; font-size: 58rpx; font-weight: 950; letter-spacing: 8rpx; }
.en { margin-top: 12rpx; color: #aa9360; font-size: 20rpx; font-weight: 900; letter-spacing: 6rpx; }
.line-mark { margin-top: 24rpx; display: flex; align-items: center; gap: 18rpx; color: #c9a24d; }
.line-mark i { width: 90rpx; height: 1rpx; background: #e8d8a4; }
.line-mark.small { margin-top: 18rpx; }
.grant { margin-top: 26rpx; color: #1d2738; font-size: 24rpx; }
.recipient { margin-top: 18rpx; color: #101a2d; font-size: 56rpx; font-weight: 950; }
.award { margin-top: 20rpx; color: #9a803b; font-size: 34rpx; font-weight: 950; }
.desc { margin-top: 16rpx; color: #555; font-size: 24rpx; line-height: 1.45; }
.category { margin-top: 18rpx; color: #101a2d; font-size: 28rpx; font-weight: 900; }
.time { margin-top: 36rpx; color: #666; font-size: 22rpx; }
.number { margin-top: 10rpx; color: #666; font-size: 21rpx; }
.version { position: absolute; right: 36rpx; bottom: 28rpx; color: #555; font-size: 24rpx; }
.hint { display: block; margin: 26rpx 0; color: #667085; text-align: center; font-size: 26rpx; font-weight: 800; }
.actions { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20rpx; }
.actions button { min-width: 0; height: 82rpx; border-radius: 18rpx; font-size: 28rpx; font-weight: 950; display: flex; align-items: center; justify-content: center; }
.soft { background: #f2f4f7; color: #111827; }
.primary, .dark { background: #111827; color: #fff; }
.save-canvas { position: fixed; left: -9999px; top: -9999px; width: 1200px; height: 780px; }
@media screen and (max-width: 760px) {
  .panel { padding: 16rpx; border-radius: 24rpx; }
  .certificate-sheet { padding: 14rpx; }
  .paper { padding: 22rpx; }
  .frame { min-height: 560rpx; padding: 46rpx 24rpx 34rpx; }
  .title { font-size: 48rpx; }
  .recipient { font-size: 46rpx; }
  .award { font-size: 29rpx; }
  .person-fusion { right: -24rpx; width: 220rpx; }
  .actions { grid-template-columns: 1fr; }
}
</style>
