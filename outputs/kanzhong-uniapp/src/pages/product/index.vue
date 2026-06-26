<template>
  <view class="product-page">
    <view class="topbar">
      <button class="back" @tap="go('/pages/home/index')">‹</button>
      <text class="page-title">{{ featured?.name || '活动产品' }}</text>
      <button class="team-pill" @tap="go('/pages/team/index')">
        <text>小凤小队</text>
        <image src="/static/legacy/product-assets/images/team-avatar.png" mode="aspectFill" />
      </button>
    </view>

    <view v-if="featured" class="product-hero">
      <image class="main-photo" :src="productImage(0)" mode="aspectFill" />
      <view class="hero-info">
        <text class="status">{{ statusText(featured.status) }}</text>
        <text class="hero-name">{{ featured.name }}</text>
        <text class="subtitle">{{ featured.subtitle }}</text>
        <view class="faces">
          <image v-for="src in faceImages" :key="src" :src="src" mode="aspectFill" />
          <text>{{ Number(featured.participants || 0) }}人参与</text>
        </view>
        <view class="counts">
          <text>♥ {{ Number(featured.wantCount || 0) }}人想买</text>
          <text>☷ {{ Number(featured.feedbackCount || 0) }}条真实反馈</text>
        </view>
        <view class="bonus-box">
          <text>本产品榜奖金池</text>
          <b>¥{{ Number(featured.bonusPool || 0).toLocaleString() }}</b>
          <image src="/static/legacy/product-assets/icons/bag.svg" mode="aspectFit" />
        </view>
      </view>
    </view>

    <view class="quick-panel">
      <button @tap="handleWant">
        <view class="circle red">♥</view>
        <view class="quick-copy">
          <text class="quick-title">我想买</text>
          <text class="quick-sub">{{ Number(featured?.wantCount || 0) }}人想买</text>
        </view>
      </button>
      <button @tap="go(`/pages/feedback/index?productId=${featured?.id || 1}`)">
        <view class="circle green">✎</view>
        <view class="quick-copy">
          <text class="quick-title">写真反馈</text>
          <text class="quick-sub">分享使用感受</text>
        </view>
      </button>
      <button @tap="go('/pages/upload/index')">
        <view class="circle orange">▣</view>
        <view class="quick-copy">
          <text class="quick-title">上传实拍</text>
          <text class="quick-sub">购物截图选填</text>
        </view>
      </button>
    </view>

    <view class="price-card">
      <text class="card-title">你能接受的价格？ <b>（单选）</b></text>
      <view class="price-grid">
        <button v-for="item in prices" :key="item.price" :class="{ active: selectedPrice === item.price }" @tap="selectedPrice = item.price">
          <text>{{ item.price }}</text>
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
        <button @tap="go('/pages/native-page/index?key=product-leaderboard')">查看完整榜单 〉</button>
      </view>
      <view class="rankers">
        <view v-for="ranker in rankers" :key="ranker.name" class="ranker">
          <view class="avatar-wrap">
            <text class="rank-crown">♛</text>
            <image :src="ranker.avatar" mode="aspectFill" />
            <text class="rank-mark">{{ ranker.rank }}</text>
          </view>
          <text>{{ ranker.name }}</text>
          <b>{{ ranker.score }}分</b>
        </view>
      </view>
      <view class="my-rank">
        <text>我的排名：第 <b>12</b> 名</text>
        <text>我的贡献：<b>36</b> 分 〉</text>
      </view>
    </view>

    <view class="feedback-card">
      <view class="feedback-head">
        <text>提交真实反馈 <b>（为大家提供真实参考）</b></text>
        <button @tap="go('/pages/certificates/index')">完成可领取证书 🏅</button>
      </view>
      <view v-for="item in feedbackItems" :key="item.title" class="feedback-row" @tap="go(item.url)">
        <view class="row-icon" :class="item.tone">{{ item.icon }}</view>
        <text>{{ item.title }} <b v-if="item.required">*</b></text>
        <text>{{ item.desc }} 〉</text>
      </view>
    </view>

    <view class="cert-banner" @tap="go('/pages/certificates/index')">
      <image src="/static/legacy/product-assets/images/certificate-banner.png" mode="aspectFill" />
      <view>
        <text>完成真实反馈可领取</text>
        <b>真实体验官证书</b>
        <text>为认真分享的你，颁发专属证书</text>
      </view>
    </view>

  </view>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import { getProducts, joinProduct, type Product } from '../../api/dui'
import { ApiError } from '../../api/request'
import { requireLogin, toast } from '../../utils/nativeData'

const products = ref<Product[]>([])
const selectedPrice = ref('79元内')

const prices = [
  { price: '69元内', votes: 68 },
  { price: '79元内', votes: 112 },
  { price: '99元内', votes: 39 },
  { price: '看直播优惠', votes: 17 }
]

const faceImages = [
  '/static/legacy/product-assets/images/user-1.png',
  '/static/legacy/product-assets/images/user-2.png',
  '/static/legacy/product-assets/images/user-3.png',
  '/static/legacy/product-assets/images/user-4.png',
  '/static/legacy/product-assets/images/user-5.png'
]

const rankers = [
  { rank: 1, name: '小雨滴', score: 128, avatar: '/static/legacy/product-assets/images/rank-1.png' },
  { rank: 2, name: '花花', score: 96, avatar: '/static/legacy/product-assets/images/rank-2.png' },
  { rank: 3, name: '小美', score: 78, avatar: '/static/legacy/product-assets/images/rank-3.png' },
  { rank: 4, name: '阳光', score: 56, avatar: '/static/legacy/product-assets/images/rank-4.png' },
  { rank: 5, name: '暖暖', score: 48, avatar: '/static/legacy/product-assets/images/rank-5.png' }
]

const feedbackItems = [
  { title: '用了多久', desc: '请选择使用时长', icon: '▣', tone: 'orange', required: true, url: '/pages/feedback/index' },
  { title: '喜欢哪里', desc: '说说你最喜欢的优点', icon: '♡', tone: 'green', required: true, url: '/pages/feedback/index' },
  { title: '不满意哪里', desc: '说说可以改进的地方', icon: '☹', tone: 'blue', required: false, url: '/pages/feedback/index' },
  { title: '购物截图（选填）', desc: '上传后更容易通过认证', icon: '▧', tone: 'red', required: false, url: '/pages/upload/index' }
]

onShow(load)

const featured = computed(() => products.value[0])

async function load() {
  try {
    products.value = await getProducts()
  } catch {
    toast('产品加载失败')
  }
}

function productImage(index: number) {
  return ['/static/legacy/product-assets/images/product-main.png'][index] || '/static/legacy/product-assets/images/product-main.png'
}

function statusText(status?: string) {
  if (status === 'price_voting') return '价格投票中'
  if (status === 'live_preview') return '直播预告'
  return '征集中'
}

async function handleWant() {
  if (!featured.value) return
  try {
    await joinProduct(featured.value.id, 'want')
    toast('已记录想买')
    await load()
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin()
    else toast('操作失败')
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
  color: #21140f;
  font-size: 64rpx;
  line-height: 1;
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
  gap: 32rpx;
}

.main-photo {
  width: 300rpx;
  height: 360rpx;
  border-radius: 18rpx;
  background: #edf2e8;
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

.hero-name {
  display: block;
  margin-top: 22rpx;
  font-size: 42rpx;
  line-height: 1.18;
  font-weight: 950;
}

.subtitle {
  display: block;
  margin-top: 16rpx;
  color: #6f625b;
  font-size: 28rpx;
}

.faces,
.counts {
  margin-top: 22rpx;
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

.bonus-box b {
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
.feedback-head text {
  font-size: 32rpx;
  font-weight: 950;
}

.feedback-head {
  min-width: 0;
}

.feedback-head > text {
  flex: 1 1 auto;
  min-width: 0;
  display: block;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  font-size: 30rpx;
}

.card-title b,
.feedback-head b {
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
  width: 168rpx;
  color: #d9821f;
  font-size: 24rpx;
  font-weight: 850;
  text-align: right;
}

.rankers {
  margin-top: 26rpx;
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 8rpx;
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
.ranker > b {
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

.ranker > b {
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
}

.my-rank b {
  color: #ff514c;
}

.feedback-row {
  min-height: 92rpx;
  display: grid;
  grid-template-columns: 56rpx minmax(0, 1fr) auto;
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

.feedback-row text:nth-child(2) {
  font-size: 28rpx;
  font-weight: 850;
}

.feedback-row text:nth-child(2) b {
  color: #ef4f52;
}

.feedback-row text:nth-child(3) {
  color: #9a918c;
  font-size: 25rpx;
}

.cert-banner {
  position: relative;
  min-height: 176rpx;
  overflow: hidden;
}

.cert-banner image {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
}

.cert-banner view {
  position: relative;
  z-index: 1;
  width: 58%;
  padding: 28rpx 24rpx 26rpx 30rpx;
}

.cert-banner text,
.cert-banner b {
  display: block;
}

.cert-banner text {
  color: #8a5b26;
  font-size: 23rpx;
  line-height: 1.25;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.cert-banner b {
  margin: 10rpx 0;
  color: #231610;
  font-size: 32rpx;
  line-height: 1.12;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
</style>
