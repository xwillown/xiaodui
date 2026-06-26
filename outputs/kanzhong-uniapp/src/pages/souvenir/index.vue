<template>
  <view class="plain-page">
    <KzHeader title="纪念品领取" subtitle="完成真实反馈后领取小队专属礼遇" back />
    <KzCard v-if="souvenir" class="hero">
      <image class="photo" src="/static/legacy/souvenir-claim-assets/images/souvenir-hero-art.png" mode="aspectFill" />
      <view class="copy">
        <text class="kicker">本月小队纪念品</text>
        <text class="title">{{ souvenir.name }}</text>
        <text class="desc">{{ souvenir.description }}</text>
        <text class="quota">剩余名额 {{ souvenir.quotaLeft }}/{{ souvenir.quotaTotal }}</text>
      </view>
    </KzCard>
    <KzCard class="steps">
      <view v-for="step in steps" :key="step" class="step">
        <text class="check">✓</text>
        <text>{{ step }}</text>
      </view>
    </KzCard>
    <KzCard class="form">
      <text class="label">收货地址 ID</text>
      <input v-model="addressId" class="field-input" type="number" placeholder="默认地址可填 1" />
      <button class="primary-btn submit" @tap="claim">提交领取申请</button>
    </KzCard>
  </view>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import KzCard from '../../components/KzCard.vue'
import KzHeader from '../../components/KzHeader.vue'
import { getSouvenirCurrent, submitSouvenirClaim, type SouvenirClaim } from '../../api/dui'
import { ApiError } from '../../api/request'
import { requireLogin, toast } from '../../utils/nativeData'

const souvenir = ref<SouvenirClaim | null>(null)
const addressId = ref('1')
const steps = ['提交真实反馈并通过审核', '上传产品实拍或购物截图', '填写收货地址并提交申请']
onShow(load)

async function load() {
  souvenir.value = await getSouvenirCurrent()
}

async function claim() {
  if (!souvenir.value) return toast('暂无可领取纪念品')
  try {
    await submitSouvenirClaim({ souvenirId: souvenir.value.id, addressId: Number(addressId.value) })
    uni.redirectTo({ url: '/pages/native-page/index?key=souvenir-apply-success' })
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin()
    else toast('申请失败')
  }
}
</script>

<style scoped>
.hero {
  min-height: 260rpx;
  display: grid;
  grid-template-columns: 238rpx minmax(0, 1fr);
  gap: 18rpx;
  background:
    radial-gradient(circle at 8% 10%, rgba(255,255,255,.9), transparent 160rpx),
    linear-gradient(105deg, #fff8e9, #fff0e5);
}
.photo { width: 238rpx; height: 220rpx; border-radius: 20rpx; background: #fff4e6; }
.copy { min-width: 0; display: flex; flex-direction: column; gap: 10rpx; }
.kicker { color: #a55b24; font-size: 24rpx; font-weight: 900; }
.title { color: #7a2d1f; font-size: 34rpx; line-height: 1.18; font-weight: 950; }
.desc, .quota { color: #75675f; font-size: 25rpx; line-height: 1.45; }
.quota { color: #ef4f52; font-weight: 900; }
.steps, .form { margin-top: 18rpx; }
.step { display: flex; gap: 12rpx; align-items: center; padding: 16rpx 0; color: #4b3a33; font-size: 27rpx; border-bottom: 1rpx solid #f4e6dc; }
.step:last-child { border-bottom: 0; }
.check { width: 42rpx; height: 42rpx; border-radius: 50%; display: inline-flex; align-items: center; justify-content: center; background: #e9f7e4; color: #399842; font-weight: 950; }
.label { color: #321f18; font-size: 28rpx; font-weight: 900; }
.submit { width: 100%; margin-top: 18rpx; }
</style>
