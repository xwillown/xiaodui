<template>
  <view class="leaderboard-page">
    <view class="leaderboard-hero">
      <text class="eyebrow">看中小队</text>
      <text class="hero-title">产品贡献榜</text>
      <text class="hero-subtitle">{{ product?.name || '真实反馈和实拍贡献排名' }}</text>
    </view>

    <view class="summary-card">
      <view class="product-heading">
        <text class="kicker">当前产品</text>
        <text class="product-name">{{ product?.name || '对外展示产品' }}</text>
      </view>
      <view class="summary-row">
        <view class="summary-item">
          <text>我的排名</text>
          <text class="summary-value">{{ myRank.ranking ? `第 ${myRank.ranking} 名` : '未上榜' }}</text>
        </view>
        <view class="summary-item">
          <text>我的贡献</text>
          <text class="summary-value">{{ myRank.score || 0 }} 分</text>
        </view>
        <view class="summary-item">
          <text>上榜人数</text>
          <text class="summary-value">{{ leaderboard.length }}</text>
        </view>
      </view>
    </view>

    <view class="rank-list">
      <view v-for="item in leaderboard" :key="item.userId" class="rank-card">
        <text class="rank" :class="{ top: item.ranking <= 3 }">{{ item.ranking }}</text>
        <image class="avatar" :src="normalizeImageUrl(item.avatarUrl, rankAvatar(item.ranking))" mode="aspectFill" />
        <view class="member-copy">
          <text class="name">{{ item.nickname || '小队成员' }}</text>
          <text class="meta">反馈 {{ item.approvedFeedbackCount || 0 }} 条 · 实拍 {{ item.approvedProofCount || 0 }} 条</text>
        </view>
        <text class="score">{{ item.score }}分</text>
      </view>
      <view v-if="!leaderboard.length" class="empty-card">
        <view class="empty-copy">
          <text class="empty-title">暂无已审核贡献</text>
          <text class="empty-subtitle">提交反馈或实拍并通过审核后，会出现在这个榜单里。</text>
        </view>
        <button class="ghost-btn" @tap="go(`/pages/feedback/index?productId=${productId}`)">去提交反馈</button>
      </view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { onLoad, onShow } from '@dcloudio/uni-app'
import { getProductLeaderboard, type Product, type ProductLeaderboard } from '../../api/dui'
import { ApiError } from '../../api/request'
import { normalizeImageUrl, requireLogin, toast } from '../../utils/nativeData'

const productId = ref(1)
const product = ref<Product | null>(null)
const leaderboard = ref<ProductLeaderboard['leaderboard']>([])
const myRank = ref<ProductLeaderboard['myRank']>({ ranking: 0, score: 0 })

onLoad((query) => {
  productId.value = Number(query?.productId || 1)
})
onShow(load)

async function load() {
  try {
    const data = await getProductLeaderboard(productId.value)
    product.value = data.product
    leaderboard.value = data.leaderboard || []
    myRank.value = data.myRank || { ranking: 0, score: 0 }
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin(`/pages/product-leaderboard/index?productId=${productId.value}`)
    else if (error instanceof ApiError && error.message) toast(error.message)
    else toast('榜单加载失败')
  }
}

function rankAvatar(ranking: number) {
  return `/static/legacy/product-assets/images/rank-${Math.min(Math.max(Number(ranking || 1), 1), 5)}.png`
}

function go(url: string) {
  uni.navigateTo({ url })
}
</script>

<style scoped>
.leaderboard-page {
  min-height: 100vh;
  padding: 28rpx 28rpx calc(56rpx + env(safe-area-inset-bottom));
  background: linear-gradient(180deg, #fff8f2 0%, #fffdfb 54%, #fff7f1 100%);
  box-sizing: border-box;
  color: #321f18;
}

.leaderboard-hero {
  display: flex;
  flex-direction: column;
  gap: 8rpx;
  padding: 20rpx 8rpx 28rpx;
}

.eyebrow {
  color: #ef4f52;
  font-size: 23rpx;
  font-weight: 900;
}

.hero-title {
  color: #2f160f;
  font-size: 46rpx;
  font-weight: 950;
  line-height: 1.12;
}

.hero-subtitle {
  color: #7f6d64;
  font-size: 26rpx;
  font-weight: 650;
  line-height: 1.45;
  word-break: break-word;
}

.summary-card {
  width: 100%;
  padding: 26rpx;
  border: 1rpx solid #f0ded6;
  border-radius: 24rpx;
  background:
    radial-gradient(circle at 92% 10%, rgba(255, 218, 188, .52), transparent 150rpx),
    rgba(255, 255, 255, .96);
  box-shadow: 0 14rpx 34rpx rgba(98, 48, 28, .07);
  box-sizing: border-box;
}

.product-heading {
  display: flex;
  flex-direction: column;
  gap: 8rpx;
  min-width: 0;
}

.kicker {
  color: #ef4f52;
  font-size: 23rpx;
  font-weight: 900;
  line-height: 1.25;
}

.product-name {
  color: #321f18;
  font-size: 36rpx;
  line-height: 1.25;
  font-weight: 950;
  word-break: break-word;
}

.summary-row {
  display: flex;
  gap: 12rpx;
  margin-top: 22rpx;
}

.summary-item {
  flex: 1;
  min-width: 0;
  min-height: 92rpx;
  padding: 16rpx 10rpx;
  border-radius: 16rpx;
  background: #fff8f3;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  box-sizing: border-box;
}

.summary-item text {
  color: #8a7a72;
  font-size: 22rpx;
  line-height: 1.25;
  text-align: center;
}

.summary-value {
  margin-top: 8rpx;
  color: #321f18 !important;
  font-size: 27rpx !important;
  font-weight: 900;
  white-space: nowrap;
}

.rank-list {
  display: flex;
  flex-direction: column;
  gap: 14rpx;
  margin-top: 18rpx;
}

.rank-card {
  width: 100%;
  min-height: 132rpx;
  padding: 22rpx;
  border: 1rpx solid #f0ded6;
  border-radius: 22rpx;
  background: rgba(255, 255, 255, .96);
  box-shadow: 0 12rpx 30rpx rgba(98, 48, 28, .06);
  display: flex;
  align-items: center;
  gap: 16rpx;
  box-sizing: border-box;
}

.rank {
  flex: 0 0 50rpx;
  width: 50rpx;
  height: 50rpx;
  border-radius: 50%;
  background: #f0eeee;
  color: #70655f;
  font-size: 24rpx;
  font-weight: 950;
  line-height: 50rpx;
  text-align: center;
}

.rank.top {
  background: #fff0ef;
  color: #ef4f52;
}

.avatar {
  flex: 0 0 76rpx;
  width: 76rpx;
  height: 76rpx;
  border-radius: 50%;
  background: #f6ede8;
}

.member-copy {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 8rpx;
}

.name {
  color: #321f18;
  font-size: 29rpx;
  font-weight: 950;
  line-height: 1.3;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.meta {
  color: #8a7a72;
  font-size: 23rpx;
  line-height: 1.3;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.score {
  flex: 0 0 auto;
  max-width: 150rpx;
  color: #ef4f52;
  font-size: 29rpx;
  font-weight: 950;
  line-height: 1.2;
  text-align: right;
  white-space: nowrap;
}

.empty-card {
  width: 100%;
  min-height: 166rpx;
  padding: 24rpx;
  border: 1rpx solid #f0ded6;
  border-radius: 22rpx;
  background: rgba(255, 255, 255, .96);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16rpx;
  box-sizing: border-box;
}

.empty-copy {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 8rpx;
}

.empty-title {
  color: #321f18;
  font-size: 28rpx;
  font-weight: 900;
}

.empty-subtitle {
  color: #75675f;
  font-size: 24rpx;
  line-height: 1.4;
}

.ghost-btn {
  flex: 0 0 180rpx;
  height: 64rpx;
  border-radius: 999rpx;
  background: #fff0ef;
  color: #ef4f52;
  font-size: 24rpx;
  font-weight: 900;
  display: flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
}

.ghost-btn::after {
  border: 0;
}
</style>
