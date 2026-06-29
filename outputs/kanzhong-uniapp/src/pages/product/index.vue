<template>
  <view class="product-page">
    <view class="topbar">
      <button class="back" @tap="go('/pages/home/index')">‹</button>
    <text class="page-title">{{ featured?.name || '对外展示产品' }}</text>
      <button class="team-pill" @tap="go('/pages/team/index')">
        <text>{{ featured?.teamName || '所属小队' }}</text>
        <image :src="teamAvatar(featured)" mode="aspectFill" />
      </button>
    </view>

    <view v-if="featured" class="product-hero">
      <view class="visual-column">
        <view class="photo-shell" :class="{ linked: featured.sourceUrl }" @tap="openProductLink()">
          <image class="main-photo" :src="productImage(featured)" mode="aspectFill" />
          <view class="photo-badge">{{ statusText(featured.status) }}</view>
        </view>
      </view>
      <view class="hero-info">
        <view v-if="featured.brandName || featured.brandLogoUrl" class="brand-strip">
          <view class="brand-logo-box">
            <image v-if="featured.brandLogoUrl" :src="brandLogo(featured)" mode="aspectFit" />
            <text v-else>{{ brandInitial(featured.brandName) }}</text>
          </view>
          <view class="brand-copy">
            <text>品牌</text>
            <text>{{ featured.brandName || '品牌产品' }}</text>
          </view>
        </view>
        <view class="product-metrics">
          <view>
            <text>{{ Number(featured.participants || 0) }}</text>
            <text>人参与</text>
          </view>
          <view>
            <text>{{ Number(featured.wantCount || 0) }}</text>
            <text>人想买</text>
          </view>
          <view>
            <text>{{ Number(featured.feedbackCount || 0) }}</text>
            <text>真实反馈</text>
          </view>
        </view>
        <view class="faces">
          <image v-for="src in faceImages" :key="src" :src="src" mode="aspectFill" />
          <text>真实体验官正在参与</text>
        </view>
        <view class="bonus-box">
          <text>本产品榜奖金池</text>
          <text class="bonus-amount">¥{{ Number(featured.bonusPool || 0).toLocaleString() }}</text>
          <image src="/static/legacy/product-assets/icons/bag.svg" mode="aspectFit" />
        </view>
      </view>
    </view>

    <view class="quick-panel">
      <button @tap="handleWant()">
        <view class="circle red">♥</view>
        <view class="quick-copy">
          <text class="quick-title">我想买</text>
          <text class="quick-sub">{{ Number(featured?.wantCount || 0) }}人想买</text>
        </view>
      </button>
      <button @tap="goProductAction('feedback')">
        <view class="circle green">✎</view>
        <view class="quick-copy">
          <text class="quick-title">写真反馈</text>
          <text class="quick-sub">分享使用感受</text>
        </view>
      </button>
      <button @tap="goProductAction('upload')">
        <view class="circle orange">▣</view>
        <view class="quick-copy">
          <text class="quick-title">上传实拍</text>
          <text class="quick-sub">购物截图选填</text>
        </view>
      </button>
    </view>

    <view class="price-card">
      <view class="card-title">
        <text>你能接受的价格？</text>
        <text class="title-note">（单选）</text>
      </view>
      <view class="price-grid">
        <button v-for="item in priceVotes" :key="item.option" :class="{ active: selectedPrice === item.option }" @tap="handlePriceVote(item.option)">
          <text>{{ item.option }}</text>
          <text>{{ item.votes }}票</text>
        </button>
      </view>
      <view class="tip-line">
        <text>💡 本产品贡献计入产品榜，也会汇总到小队总榜。</text>
        <button @tap="go('/pages/rules/index')">规则说明 〉</button>
      </view>
    </view>

    <view class="rank-card">
      <view class="rank-head">
        <text>产品贡献榜 TOP5</text>
        <button @tap="go(`/pages/product-leaderboard/index?productId=${featured?.id || 1}`)">查看完整榜单 〉</button>
      </view>
      <view class="rankers">
        <view v-for="ranker in rankers" :key="ranker.userId || ranker.nickname" class="ranker">
          <view class="avatar-wrap">
            <text class="rank-crown">♛</text>
            <image :src="normalizeImageUrl(ranker.avatarUrl, rankAvatar(ranker.ranking))" mode="aspectFill" />
            <text class="rank-mark">{{ ranker.ranking }}</text>
          </view>
          <text>{{ ranker.nickname }}</text>
          <text class="rank-score">{{ ranker.score }}分</text>
        </view>
      </view>
      <view v-if="!rankers.length" class="empty-rank">暂无已审核贡献，提交反馈并通过后上榜。</view>
      <view class="my-rank">
        <view class="my-rank-item">
          <text>我的排名：</text>
          <text class="my-rank-value">{{ myRank.ranking ? `第 ${myRank.ranking} 名` : '未上榜' }}</text>
        </view>
        <view class="my-rank-item">
          <text>我的贡献：</text>
          <text class="my-rank-value">{{ myRank.score || 0 }}</text>
          <text> 分 〉</text>
        </view>
      </view>
    </view>

    <view class="feedback-card">
      <view class="feedback-head">
        <view class="feedback-title">
          <text>提交真实反馈</text>
          <text class="title-note">（为大家提供真实参考）</text>
        </view>
        <button @tap="go('/pages/certificates/index')">完成可领取证书 🏅</button>
      </view>
      <view v-for="item in feedbackItems" :key="item.title" class="feedback-row" @tap="goFeedbackItem(item.url)">
        <view class="row-icon" :class="item.tone">{{ item.icon }}</view>
        <view class="feedback-row-title">
          <text>{{ item.title }}</text>
          <text v-if="item.required" class="required-mark">*</text>
        </view>
        <text>{{ item.desc }} 〉</text>
      </view>
    </view>

    <view class="cert-banner" @tap="go('/pages/certificates/index')">
      <image class="cert-art" src="/static/legacy/product-assets/images/certificate-banner.png" mode="aspectFit" />
      <view class="cert-copy">
        <text class="cert-kicker">完成真实反馈可领取</text>
        <text class="cert-title">真实体验官证书</text>
        <text class="cert-sub">为认真分享的你，颁发专属证书</text>
      </view>
    </view>

  </view>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { onLoad, onShow } from '@dcloudio/uni-app'
import { getProductInsights, getProducts, joinProduct, voteProductPrice, type Product, type ProductInsights } from '../../api/dui'
import { ApiError } from '../../api/request'
import { normalizeImageUrl, requireLogin, toast } from '../../utils/nativeData'

const products = ref<Product[]>([])
const selectedPrice = ref('')
const selectedProductId = ref(0)
const priceVotes = ref<ProductInsights['priceVotes']>([])
const rankers = ref<ProductInsights['leaderboard']>([])
const myRank = ref<ProductInsights['myRank']>({ ranking: 0, score: 0 })

const faceImages = [
  '/static/legacy/product-assets/images/user-1.png',
  '/static/legacy/product-assets/images/user-2.png',
  '/static/legacy/product-assets/images/user-3.png',
  '/static/legacy/product-assets/images/user-4.png',
  '/static/legacy/product-assets/images/user-5.png'
]

const feedbackItems = [
  { title: '用了多久', desc: '请选择使用时长', icon: '▣', tone: 'orange', required: true, url: '/pages/feedback/index' },
  { title: '喜欢哪里', desc: '说说你最喜欢的优点', icon: '♡', tone: 'green', required: true, url: '/pages/feedback/index' },
  { title: '不满意哪里', desc: '说说可以改进的地方', icon: '☹', tone: 'blue', required: false, url: '/pages/feedback/index' },
  { title: '购物截图（选填）', desc: '上传后更容易通过认证', icon: '▧', tone: 'red', required: false, url: '/pages/feedback/index' }
]

onLoad((query) => {
  selectedProductId.value = Number(query?.productId || 0)
})
onShow(load)

const featured = computed(() => {
  if (!selectedProductId.value) return products.value[0]
  return products.value.find((product) => Number(product.id) === Number(selectedProductId.value)) || products.value[0]
})

function feedbackItemUrl(url: string) {
  if (url.includes('/pages/upload/index')) return `/pages/upload/index?productId=${featured.value?.id || 1}`
  if (url.includes('/pages/feedback/index')) return `/pages/feedback/index?productId=${featured.value?.id || 1}`
  return url
}

function goFeedbackItem(url: string) {
  const targetUrl = feedbackItemUrl(url)
  if (targetUrl.includes('/pages/upload/index')) {
    goProductAction('upload')
    return
  }
  if (targetUrl.includes('/pages/feedback/index')) {
    goProductAction('feedback')
    return
  }
  go(targetUrl)
}

async function load() {
  try {
    applyPendingProduct()
    products.value = await getProducts()
    if (featured.value) await loadInsights()
  } catch {
    toast('产品加载失败')
  }
}

function applyPendingProduct() {
  const pending = Number(uni.getStorageSync('kanzhongPendingProductId') || 0)
  if (pending) {
    selectedProductId.value = pending
    uni.removeStorageSync('kanzhongPendingProductId')
  }
}

async function loadInsights() {
  if (!featured.value) return
  const data = await getProductInsights(featured.value.id)
  priceVotes.value = data.priceVotes || []
  selectedPrice.value = data.myPriceVote || ''
  rankers.value = data.leaderboard || []
  myRank.value = data.myRank || { ranking: 0, score: 0 }
}

function productImage(product?: Product) {
  return normalizeImageUrl(product?.imageUrl, '/static/legacy/product-assets/images/product-main.png')
}

function brandLogo(product?: Product) {
  return normalizeImageUrl(product?.brandLogoUrl, '')
}

function brandInitial(value?: string) {
  return String(value || '品').replace(/^PRAMY\/?/i, 'P').slice(0, 1).toUpperCase()
}

function teamAvatar(product?: Product) {
  return normalizeImageUrl(product?.teamAvatarUrl, '/static/mine/images/default-avatar.png')
}

function rankAvatar(ranking: number) {
  return `/static/legacy/product-assets/images/rank-${Math.min(Math.max(Number(ranking || 1), 1), 5)}.png`
}

function statusText(status?: string) {
  if (status === 'price_voting') return '价格投票中'
  if (status === 'live_preview') return '直播预告'
  return '征集中'
}

function openProductLink() {
  const url = featured.value?.sourceUrl || ''
  if (!url) return
  // #ifdef H5
  window.open(url, '_blank')
  // #endif
  // #ifndef H5
  uni.setClipboardData({
    data: url,
    success: () => toast('商品链接已复制，请在浏览器打开')
  })
  // #endif
}

async function handleWant() {
  if (!featured.value) return
  try {
    await joinProduct(featured.value.id, 'want')
    toast('已记录想买')
    await load()
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin()
    else toast(error instanceof ApiError && error.message ? error.message : '操作失败')
  }
}

async function goProductAction(type: 'feedback' | 'upload') {
  if (!featured.value) return
  const url = type === 'feedback'
    ? `/pages/feedback/index?productId=${featured.value.id}`
    : `/pages/upload/index?productId=${featured.value.id}`
  try {
    await joinProduct(featured.value.id, 'join')
    go(url)
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin(url)
    else toast(error instanceof ApiError && error.message ? error.message : '操作失败')
  }
}

async function handlePriceVote(option: string) {
  if (!featured.value) return
  try {
    const data = await voteProductPrice(featured.value.id, option)
    selectedPrice.value = data.myPriceVote || option
    priceVotes.value = data.priceVotes || []
    rankers.value = data.leaderboard || []
    myRank.value = data.myRank || { ranking: 0, score: 0 }
    toast('投票已记录')
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin()
    else if (error instanceof ApiError && error.message) toast(error.message)
    else toast('投票失败')
  }
}

function go(url: string) {
  if (isTabPage(url)) uni.switchTab({ url: stripQuery(url) })
  else uni.navigateTo({ url })
}

function isTabPage(url: string) {
  return ['/pages/home/index', '/pages/team/index', '/pages/product/index', '/pages/mine/index'].includes(stripQuery(url))
}

function stripQuery(url: string) {
  return url.split('?')[0]
}
</script>

<style scoped>
.product-page {
  min-height: 100vh;
  padding: 26rpx 26rpx calc(160rpx + env(safe-area-inset-bottom));
  background: linear-gradient(180deg, #fffaf6 0%, #fffdfb 52%, #fff8f2 100%);
  color: #241510;
}

.topbar {
  height: 72rpx;
  display: grid;
  grid-template-columns: 64rpx minmax(0, 1fr) 190rpx;
  align-items: center;
  gap: 16rpx;
}

.back {
  width: 64rpx;
  height: 64rpx;
  color: #21140f;
  font-size: 50rpx;
  line-height: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}

.page-title {
  text-align: center;
  font-size: 38rpx;
  font-weight: 950;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.team-pill {
  height: 62rpx;
  border-radius: 999rpx;
  background: #fff0e6;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10rpx;
  color: #d95d31;
  font-size: 25rpx;
  font-weight: 900;
}

.team-pill image {
  width: 50rpx;
  height: 50rpx;
  border-radius: 50%;
}

.product-hero {
  margin-top: 28rpx;
  display: grid;
  grid-template-columns: 300rpx minmax(0, 1fr);
  gap: 30rpx;
  align-items: start;
}

.visual-column {
  width: 300rpx;
  min-width: 0;
}

.photo-shell {
  position: relative;
  width: 300rpx;
  min-height: 360rpx;
  padding: 10rpx;
  border-radius: 24rpx;
  background: #fff;
  border: 1rpx solid #f0ded6;
  box-shadow: 0 18rpx 42rpx rgba(88, 42, 22, .09);
  box-sizing: border-box;
}

.main-photo {
  width: 280rpx;
  height: 340rpx;
  border-radius: 18rpx;
  background: #edf2e8;
}

.photo-badge {
  position: absolute;
  left: 24rpx;
  top: 24rpx;
  min-height: 46rpx;
  padding: 0 18rpx;
  border-radius: 999rpx;
  background: #dff4d9;
  color: #208a35;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 23rpx;
  font-weight: 950;
  box-shadow: 0 10rpx 22rpx rgba(27, 118, 51, .12);
}

.hero-info {
  min-width: 0;
}

.status {
  display: inline-flex;
  min-height: 56rpx;
  padding: 0 28rpx;
  border-radius: 999rpx;
  background: #dff4d9;
  color: #208a35;
  align-items: center;
  font-size: 28rpx;
  font-weight: 900;
}

.brand-strip {
  display: flex;
  max-width: 100%;
  min-height: 72rpx;
  padding: 8rpx 16rpx 8rpx 10rpx;
  border: 1rpx solid #efd8ce;
  border-radius: 999rpx;
  background: linear-gradient(135deg, #fffaf7, #fff1ea);
  align-items: center;
  gap: 14rpx;
  box-sizing: border-box;
  box-shadow: 0 10rpx 24rpx rgba(118, 59, 35, .07);
}

.brand-logo-box {
  flex: 0 0 124rpx;
  width: 124rpx;
  height: 56rpx;
  border-radius: 999rpx;
  background: #fff;
  border: 1rpx solid #f1ded7;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}

.brand-logo-box image {
  width: 104rpx;
  height: 40rpx;
}

.brand-logo-box text {
  color: #9b5f3f;
  font-size: 25rpx;
  font-weight: 950;
}

.brand-copy {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 2rpx;
}

.brand-copy text:first-child {
  color: #b89482;
  font-size: 19rpx;
  font-weight: 850;
}

.brand-copy text:last-child {
  min-width: 0;
  color: #9b5f3f;
  font-size: 25rpx;
  font-weight: 950;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.product-metrics {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 10rpx;
  margin-top: 16rpx;
}

.product-metrics view {
  min-width: 0;
  min-height: 76rpx;
  padding: 10rpx 6rpx;
  border-radius: 14rpx;
  background: #fff;
  border: 1rpx solid #f0ded6;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  box-sizing: border-box;
}

.product-metrics text:first-child {
  color: #321f18;
  font-size: 28rpx;
  font-weight: 950;
  line-height: 1;
}

.product-metrics text:last-child {
  margin-top: 6rpx;
  color: #8a766f;
  font-size: 20rpx;
  font-weight: 800;
  white-space: nowrap;
}

.faces,
.counts {
  margin-top: 18rpx;
  display: flex;
  align-items: center;
  gap: 10rpx;
  flex-wrap: wrap;
  color: #4d403a;
  font-size: 25rpx;
}

.faces image {
  width: 38rpx;
  height: 38rpx;
  border-radius: 50%;
  margin-right: -16rpx;
  border: 2rpx solid #fff;
}

.faces text {
  margin-left: 16rpx;
  color: #6f625b;
  font-size: 23rpx;
  font-weight: 800;
}

.counts {
  gap: 28rpx;
}

.bonus-box {
  position: relative;
  min-height: 110rpx;
  margin-top: 20rpx;
  padding: 18rpx 22rpx;
  border-radius: 16rpx;
  border: 1rpx solid #efcf9b;
  background: linear-gradient(135deg, #fff7df, #fff1d8);
  overflow: hidden;
}

.bonus-box text {
  display: block;
  color: #b6681a;
  font-size: 26rpx;
  font-weight: 850;
}

.bonus-amount {
  display: block;
  margin-top: 6rpx;
  color: #ff514c;
  font-size: 54rpx;
  line-height: 1;
}

.bonus-box image {
  position: absolute;
  right: 18rpx;
  bottom: 14rpx;
  width: 70rpx;
  height: 70rpx;
  opacity: .8;
}

.quick-panel,
.price-card,
.rank-card,
.feedback-card,
.cert-banner {
  margin-top: 24rpx;
  border-radius: 18rpx;
  border: 1rpx solid #f0ded6;
  background: rgba(255, 255, 255, .94);
  box-shadow: 0 12rpx 34rpx rgba(110, 52, 27, .07);
}

.quick-panel {
  min-height: 116rpx;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
}

.quick-panel button {
  min-width: 0;
  padding: 18rpx 10rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10rpx;
  border-right: 1rpx solid #f0ded6;
}

.quick-panel button:last-child {
  border-right: 0;
}

.circle {
  width: 58rpx;
  height: 58rpx;
  border-radius: 50%;
  border: 3rpx solid currentColor;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 28rpx;
  flex: 0 0 auto;
}

.red { color: #ff514c; }
.green { color: #22a646; }
.orange { color: #ef971e; }

.quick-copy {
  min-width: 0;
  flex: 1;
}

.quick-title {
  display: block;
  color: #231610;
  font-size: 27rpx;
  font-weight: 950;
  text-align: left;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.quick-sub {
  display: block;
  margin-top: 7rpx;
  color: #7c6f68;
  font-size: 21rpx;
  text-align: left;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.price-card,
.rank-card,
.feedback-card {
  padding: 24rpx;
}

.card-title,
.rank-head text,
.feedback-title > text:first-child {
  font-size: 32rpx;
  font-weight: 950;
}

.card-title,
.feedback-head {
  min-width: 0;
}

.card-title,
.feedback-title {
  flex: 1 1 auto;
  min-width: 0;
  display: flex;
  align-items: baseline;
  gap: 8rpx;
  overflow: hidden;
}

.card-title > text:first-child,
.feedback-title > text:first-child {
  min-width: 0;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.title-note {
  flex: 0 0 auto;
  color: #7c6f68;
  font-size: 22rpx;
  font-weight: 500;
  white-space: nowrap;
}

.price-grid {
  margin-top: 24rpx;
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14rpx;
}

.price-grid button {
  min-width: 0;
  height: 88rpx;
  padding: 0 12rpx;
  border-radius: 16rpx;
  border: 1rpx solid #eadbd2;
  background: #fffaf6;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  line-height: 1;
  box-sizing: border-box;
  overflow: hidden;
}

.price-grid button::after {
  border: 0;
}

.price-grid button.active {
  border-color: #ff514c;
  background: #fff8f7;
}

.price-grid text:first-child {
  display: block;
  max-width: 100%;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  font-size: 29rpx;
  font-weight: 950;
}

.price-grid text:last-child {
  display: block;
  margin-top: 8rpx;
  color: #7c6f68;
  font-size: 24rpx;
}

.price-grid .active text:first-child {
  color: #ff514c;
}

.tip-line,
.rank-head,
.feedback-head,
.my-rank {
  display: flex;
  justify-content: space-between;
  gap: 18rpx;
  align-items: center;
}

.tip-line {
  margin-top: 24rpx;
  color: #a75b22;
  font-size: 25rpx;
  min-width: 0;
}

.tip-line > text {
  flex: 1 1 auto;
  min-width: 0;
  display: block;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.tip-line button,
.rank-head button,
.feedback-head button {
  flex: 0 0 auto;
  height: 44rpx;
  padding: 0;
  background: transparent;
  color: #8a7d76;
  font-size: 25rpx;
  white-space: nowrap;
  line-height: 1;
}

.tip-line button::after,
.rank-head button::after,
.feedback-head button::after {
  border: 0;
}

.feedback-head button {
  width: 232rpx;
  padding: 0 8rpx;
  color: #d9821f;
  font-size: 24rpx;
  font-weight: 850;
  display: flex;
  align-items: center;
  justify-content: flex-end;
  overflow: hidden;
  text-align: right;
}

.rankers {
  margin-top: 26rpx;
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 8rpx;
}

.empty-rank {
  margin-top: 18rpx;
  padding: 22rpx;
  border-radius: 18rpx;
  background: #fff8f3;
  color: #806f66;
  font-size: 25rpx;
  line-height: 1.45;
  text-align: center;
}

.ranker {
  position: relative;
  text-align: center;
  min-width: 0;
}

.avatar-wrap {
  position: relative;
  display: inline-flex;
  width: 84rpx;
  height: 84rpx;
  align-items: center;
  justify-content: center;
}

.avatar-wrap image {
  width: 76rpx;
  height: 76rpx;
  border-radius: 50%;
  border: 4rpx solid #fff4ee;
  box-shadow: 0 8rpx 18rpx rgba(96, 47, 27, 0.1);
}

.rank-crown {
  position: absolute;
  left: -8rpx;
  top: -14rpx;
  color: #e8a13f;
  font-size: 30rpx;
  line-height: 1;
  transform: rotate(-12deg);
}

.rank-mark {
  position: absolute;
  right: 0;
  bottom: 4rpx;
  width: 28rpx;
  height: 28rpx;
  border-radius: 50%;
  background: #f3e6d8;
  color: #9b6b37;
  font-size: 17rpx;
  line-height: 28rpx;
  text-align: center;
  font-weight: 950;
}

.ranker > text,
.rank-score {
  display: block;
}

.ranker > text {
  margin-top: 10rpx;
  font-size: 25rpx;
  font-weight: 750;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.rank-score {
  margin-top: 6rpx;
  font-size: 25rpx;
  color: #1f120d;
}

.my-rank {
  margin-top: 24rpx;
  padding: 18rpx 24rpx;
  border-radius: 16rpx;
  background: #fff0ef;
  font-size: 28rpx;
  min-width: 0;
}

.my-rank-item {
  min-width: 0;
  display: flex;
  align-items: center;
  white-space: nowrap;
}

.my-rank-value {
  color: #ff514c;
  font-weight: 900;
}

.feedback-row {
  min-height: 92rpx;
  display: grid;
  grid-template-columns: 56rpx minmax(0, 1fr) minmax(180rpx, 230rpx);
  gap: 16rpx;
  align-items: center;
  border-top: 1rpx solid #f0ded6;
}

.feedback-row:first-of-type {
  margin-top: 18rpx;
}

.row-icon {
  width: 48rpx;
  height: 48rpx;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #fff3df;
}

.row-icon.green { color: #22a646; background: #e8f7e5; }
.row-icon.blue { color: #4f79b8; background: #eaf1ff; }
.row-icon.red { color: #ef4f52; background: #fff0ef; }

.feedback-row-title {
  min-width: 0;
  display: flex;
  align-items: center;
  gap: 4rpx;
  overflow: hidden;
}

.feedback-row-title text:first-child {
  min-width: 0;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  font-size: 28rpx;
  font-weight: 850;
}

.required-mark {
  flex: 0 0 auto;
  color: #ef4f52;
  font-size: 28rpx;
  font-weight: 950;
}

.feedback-row text:nth-child(3) {
  min-width: 0;
  color: #9a918c;
  font-size: 25rpx;
  text-align: right;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.cert-banner {
  position: relative;
  min-height: 180rpx;
  padding: 26rpx 222rpx 26rpx 30rpx;
  display: flex;
  align-items: center;
  overflow: hidden;
  background: linear-gradient(105deg, #fffaf0 0%, #fff2df 64%, #ffe8c8 100%);
  box-sizing: border-box;
}

.cert-banner .cert-art {
  position: absolute;
  right: 18rpx;
  top: 18rpx;
  width: 184rpx;
  height: 144rpx;
  border-radius: 12rpx;
  opacity: .92;
}

.cert-banner .cert-copy {
  position: relative;
  z-index: 1;
  min-width: 0;
  width: 100%;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.cert-kicker,
.cert-title,
.cert-sub {
  display: block;
  max-width: 100%;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.cert-kicker {
  color: #9a5c23;
  font-size: 24rpx;
  line-height: 1.2;
  font-weight: 850;
}

.cert-title {
  margin: 10rpx 0;
  color: #231610;
  font-size: 34rpx;
  line-height: 1.18;
  font-weight: 950;
}

.cert-sub {
  color: #8a5b26;
  font-size: 24rpx;
  line-height: 1.25;
}

</style>
