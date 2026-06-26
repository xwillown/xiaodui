<template>
  <view class="plain-page">
    <KzHeader title="规则说明" subtitle="小队、产品、反馈、证书和纪念品的基础规则" back />
    <view class="list">
      <KzCard v-for="(rule, index) in rules" :key="rule.title" class="rule">
        <text class="num">{{ index + 1 }}</text>
        <view class="copy">
          <text class="title">{{ rule.title }}</text>
          <text class="summary">{{ rule.summary }}</text>
        </view>
      </KzCard>
    </view>
  </view>
</template>

<script setup lang="ts">
import KzCard from '../../components/KzCard.vue'
import KzHeader from '../../components/KzHeader.vue'
import { rules } from '../../utils/nativeData'
</script>

<style scoped>
.list { display: grid; gap: 16rpx; }
.rule {
  min-height: 150rpx;
  display: grid;
  grid-template-columns: 62rpx minmax(0, 1fr);
  gap: 18rpx;
  background: linear-gradient(135deg, rgba(255,255,255,.96), rgba(255,250,246,.92));
}
.num { width: 62rpx; height: 62rpx; border-radius: 50%; display: flex; align-items: center; justify-content: center; background: #ffefe6; color: #ef4f52; font-size: 30rpx; font-weight: 950; }
.copy { min-width: 0; }
.title { color: #321f18; font-size: 31rpx; font-weight: 950; }
.summary { display: block; margin-top: 10rpx; color: #75675f; font-size: 26rpx; line-height: 1.55; }
</style>
