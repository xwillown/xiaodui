<template>
  <view class="plain-page">
    <KzHeader title="推荐产品" subtitle="把你正在用或觉得值得的小物提交给队长确认" back />
    <KzCard class="form">
      <view class="accent-line" />
      <view class="field">
        <text class="label">产品名称</text>
        <input v-model="form.name" class="field-input" placeholder="请填写产品名称" />
      </view>
      <view class="field">
        <text class="label">产品品类</text>
        <input v-model="form.category" class="field-input" placeholder="护肤美妆 / 家居日用 / 健康滋补" />
      </view>
      <view class="field">
        <text class="label">购买渠道</text>
        <input v-model="form.channel" class="field-input" placeholder="例如：天猫 / 京东 / 线下门店" />
      </view>
      <view class="field">
        <text class="label">参考价格</text>
        <input v-model="form.referencePrice" class="field-input" placeholder="例如：￥89 / 129元" />
      </view>
      <view class="field">
        <text class="label">推荐理由</text>
        <textarea v-model="form.reason" class="field-textarea" maxlength="300" placeholder="为什么想推荐给小队？" />
      </view>
      <view class="chips">
        <button v-for="item in relations" :key="item" :class="{ active: form.relation === item }" @tap="form.relation = item">{{ item }}</button>
      </view>
      <button class="primary-btn submit" @tap="submit">提交给队长确认</button>
    </KzCard>
  </view>
</template>

<script setup lang="ts">
import { reactive } from 'vue'
import KzCard from '../../components/KzCard.vue'
import KzHeader from '../../components/KzHeader.vue'
import { submitProductRecommendation } from '../../api/dui'
import { ApiError } from '../../api/request'
import { requireLogin, toast } from '../../utils/nativeData'

const relations = ['我用过', '想买', '朋友推荐']
const form = reactive({
  name: '',
  category: '',
  channel: '',
  referencePrice: '',
  reason: '',
  relation: '我用过'
})

async function submit() {
  if (!form.name.trim()) return toast('请填写产品名称')
  if (!form.reason.trim()) return toast('请填写推荐理由')
  try {
    await submitProductRecommendation(form)
    uni.redirectTo({ url: '/pages/native-page/index?key=recommend-submit-success' })
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin()
    else toast('提交失败')
  }
}
</script>

<style scoped>
.form {
  position: relative;
  display: flex;
  flex-direction: column;
  gap: 22rpx;
  background: rgba(255,255,255,.95);
}
.accent-line { width: 82rpx; height: 10rpx; border-radius: 999rpx; background: #ef4f52; }
.field { display: flex; flex-direction: column; gap: 12rpx; }
.label { color: #321f18; font-size: 28rpx; font-weight: 900; }
.chips { display: flex; gap: 12rpx; flex-wrap: wrap; }
.chips button { min-width: 0; height: 64rpx; padding: 0 24rpx; border-radius: 999rpx; border: 1rpx solid #eadbd2; background: #fff; color: #675850; font-size: 26rpx; white-space: nowrap; }
.chips button.active { color: #ef4f52; border-color: #ffb5af; background: #fff0ef; font-weight: 900; }
.submit { width: 100%; }
</style>
