<template>
  <view class="rules-page">
    <view class="rules-hero">
      <view class="hero-copy">
        <text class="eyebrow">看中小队</text>
        <text class="hero-title">规则说明</text>
        <text class="hero-subtitle">了解小队、产品、反馈、证书和纪念品的基础规则</text>
      </view>
    </view>

    <view class="rule-list">
      <view v-for="(rule, index) in rules" :key="`${index}-${rule.title}`" class="rule-card">
        <view class="rule-index">
          <text>{{ index + 1 }}</text>
        </view>
        <view class="rule-copy">
          <text class="rule-title">{{ rule.title }}</text>
          <text class="rule-summary">{{ rule.summary }}</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import { getRules, type AppRule } from '../../api/dui'
import { rules as defaultRules } from '../../utils/nativeData'

const rules = ref<AppRule[]>(defaultRules)

onShow(loadRules)

async function loadRules() {
  try {
    const data = await getRules()
    if (data.length) rules.value = data
  } catch {
    rules.value = defaultRules
  }
}

</script>

<style scoped>
.rules-page {
  min-height: 100vh;
  padding: 28rpx 28rpx calc(56rpx + env(safe-area-inset-bottom));
  background: linear-gradient(180deg, #fff8f2 0%, #fffdfb 54%, #fff7f1 100%);
  box-sizing: border-box;
  color: #321f18;
}

.rules-hero {
  display: flex;
  align-items: flex-start;
  padding: 20rpx 8rpx 28rpx;
}

.hero-copy {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 8rpx;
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
}

.rule-list {
  display: flex;
  flex-direction: column;
  gap: 18rpx;
}

.rule-card {
  width: 100%;
  min-height: 150rpx;
  padding: 24rpx;
  border: 1rpx solid #f0ded6;
  border-radius: 22rpx;
  background: linear-gradient(135deg, rgba(255, 255, 255, .98), rgba(255, 250, 246, .94));
  box-shadow: 0 14rpx 34rpx rgba(98, 48, 28, .07);
  display: flex;
  align-items: flex-start;
  gap: 20rpx;
  box-sizing: border-box;
}

.rule-index {
  flex: 0 0 62rpx;
  width: 62rpx;
  height: 62rpx;
  border-radius: 50%;
  background: #ffefe6;
  color: #ef4f52;
  display: flex;
  align-items: center;
  justify-content: center;
}

.rule-index text {
  color: #ef4f52;
  font-size: 30rpx;
  font-weight: 950;
  line-height: 1;
}

.rule-copy {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 10rpx;
}

.rule-title {
  width: 100%;
  color: #321f18;
  font-size: 31rpx;
  font-weight: 950;
  line-height: 1.3;
  word-break: break-word;
}

.rule-summary {
  width: 100%;
  color: #75675f;
  font-size: 26rpx;
  line-height: 1.56;
  word-break: break-word;
}
</style>
