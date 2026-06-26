<template>
  <view class="plain-page">
    <KzHeader title="上传产品实拍" subtitle="补充图片资料，帮助队长确认真实使用" back />
    <KzCard class="form">
      <view class="accent-line" />
      <text class="label">上传类型</text>
      <view class="chips">
        <button v-for="item in kinds" :key="item.value" :class="{ active: kind === item.value }" @tap="kind = item.value">{{ item.label }}</button>
      </view>
      <text class="label">图片</text>
      <ImageUploader v-model="imageUrls" label="+ 选择图片" :kind="kind" />
      <text class="label">备注</text>
      <textarea v-model="note" class="field-textarea" placeholder="可说明产品来源、使用场景或需要队长注意的点" />
      <button class="primary-btn submit" @tap="submit">提交上传记录</button>
    </KzCard>
  </view>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import KzCard from '../../components/KzCard.vue'
import KzHeader from '../../components/KzHeader.vue'
import ImageUploader from '../../components/ImageUploader.vue'
import { uploadProofRecord } from '../../api/dui'
import { ApiError } from '../../api/request'
import { requireLogin, toast } from '../../utils/nativeData'

const kinds = [
  { label: '产品实拍', value: 'product' },
  { label: '购物截图', value: 'receipt' },
  { label: '补充资料', value: 'supplement' }
]
const kind = ref('product')
const imageUrls = ref<string[]>([])
const note = ref('')

async function submit() {
  if (!imageUrls.value.length) return toast('请先选择图片')
  try {
    await uploadProofRecord({ kind: kind.value, imageUrls: imageUrls.value, note: note.value })
    uni.redirectTo({ url: '/pages/native-page/index?key=upload-success' })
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
  gap: 20rpx;
  background: rgba(255,255,255,.95);
}
.accent-line { width: 82rpx; height: 10rpx; border-radius: 999rpx; background: #ef4f52; }
.label { color: #321f18; font-size: 28rpx; font-weight: 900; }
.chips { display: flex; gap: 12rpx; flex-wrap: wrap; }
.chips button { min-width: 0; height: 64rpx; padding: 0 24rpx; border-radius: 999rpx; border: 1rpx solid #eadbd2; background: #fff; color: #675850; font-size: 26rpx; white-space: nowrap; }
.chips button.active { color: #ef4f52; border-color: #ffb5af; background: #fff0ef; font-weight: 900; }
.submit { width: 100%; }
</style>
