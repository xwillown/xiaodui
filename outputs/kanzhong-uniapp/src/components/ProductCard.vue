<template>
  <KzCard class="product-card" :padded="false">
    <view class="body">
      <image class="thumb" :src="image" mode="aspectFill" />
      <view class="main">
        <view class="title-line">
          <text class="title">{{ product.name }}</text>
          <StatusTag :status="product.status" />
        </view>
        <text class="subtitle">{{ product.subtitle || '真实体验征集中' }}</text>
        <view class="meta">
          <text>奖金池 ¥{{ Number(product.bonusPool || 0).toFixed(0) }}</text>
          <text>{{ Number(product.participants || 0) }} 人参与</text>
          <text>{{ Number(product.feedbackCount || 0) }} 条反馈</text>
        </view>
      </view>
    </view>
    <view class="actions">
      <button class="ghost-btn" @tap="$emit('rank', product)">看榜</button>
      <button class="ghost-btn" @tap="$emit('want', product)">想买</button>
      <button class="primary-btn" @tap="$emit('feedback', product)">写反馈</button>
    </view>
  </KzCard>
</template>

<script setup lang="ts">
import KzCard from './KzCard.vue'
import StatusTag from './StatusTag.vue'
import type { Product } from '../api/dui'

defineProps<{
  product: Product
  image: string
}>()

defineEmits<{
  want: [product: Product]
  feedback: [product: Product]
  rank: [product: Product]
}>()
</script>

<style scoped>
:host { display: block; width: 100%; }
.product-card { display: block; width: 100%; }
.body { display: grid; grid-template-columns: 176rpx minmax(0, 1fr); gap: 18rpx; padding: 22rpx; }
.thumb { width: 176rpx; height: 176rpx; border-radius: 18rpx; background: #f7eee8; }
.main { min-width: 0; }
.title-line { display: flex; gap: 10rpx; align-items: flex-start; justify-content: space-between; }
.title { min-width: 0; color: #311a12; font-size: 32rpx; line-height: 1.25; font-weight: 950; }
.subtitle { display: block; margin-top: 10rpx; color: #6f625b; font-size: 25rpx; line-height: 1.4; }
.meta { display: flex; flex-wrap: wrap; gap: 10rpx 16rpx; margin-top: 18rpx; color: #8d7d75; font-size: 22rpx; }
.actions { display: grid; grid-template-columns: 1fr 1fr 1.25fr; gap: 14rpx; padding: 0 22rpx 22rpx; }
</style>
