<template>
  <view class="card" :class="{ padded }">
    <slot />
  </view>
</template>

<script setup lang="ts">
withDefaults(defineProps<{ padded?: boolean }>(), {
  padded: true
})
</script>

<style scoped>
:host {
  display: block;
  width: 100%;
}

.card {
  display: block;
  width: 100%;
  border: 1rpx solid #f0ded6;
  border-radius: 20rpx;
  background: rgba(255, 255, 255, 0.9);
  box-shadow: 0 16rpx 42rpx rgba(98, 48, 28, 0.08);
  overflow: hidden;
}

.padded {
  padding: 24rpx;
}
</style>
