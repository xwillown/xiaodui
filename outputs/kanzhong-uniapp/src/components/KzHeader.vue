<template>
  <view class="header">
    <button v-if="back" class="icon-btn" @tap="goBack">‹</button>
    <view class="copy">
      <text v-if="eyebrow" class="eyebrow">{{ eyebrow }}</text>
      <text class="title">{{ title }}</text>
      <text v-if="subtitle" class="subtitle">{{ subtitle }}</text>
    </view>
    <slot name="right" />
  </view>
</template>

<script setup lang="ts">
defineProps<{
  title: string
  subtitle?: string
  eyebrow?: string
  back?: boolean
}>()

function goBack() {
  const pages = getCurrentPages()
  if (pages.length > 1) {
    uni.navigateBack()
  } else {
    uni.reLaunch({ url: '/pages/home/index' })
  }
}
</script>

<style scoped>
.header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 18rpx;
  min-height: 148rpx;
  margin-bottom: 28rpx;
}

.copy {
  min-width: 0;
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 8rpx;
}

.eyebrow {
  color: #ef4f52;
  font-size: 24rpx;
  font-weight: 850;
}

.title {
  color: #3d1a0f;
  font-size: 48rpx;
  line-height: 1.1;
  font-weight: 950;
}

.subtitle {
  color: #75675f;
  font-size: 26rpx;
  line-height: 1.45;
}

.icon-btn {
  width: 68rpx;
  height: 68rpx;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 1rpx solid #eadbd2;
  background: rgba(255, 255, 255, 0.84);
  color: #4a342b;
  font-size: 48rpx;
  line-height: 1;
  flex: 0 0 auto;
}
</style>
