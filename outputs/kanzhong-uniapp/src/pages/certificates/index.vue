<template>
  <view class="plain-page">
    <KzHeader title="荣誉证书" subtitle="认真参与小队活动，解锁更多荣誉" back />
    <view class="stats">
      <KzCard class="stat"><text class="num">{{ unlocked }}</text><text>已获得</text></KzCard>
      <KzCard class="stat"><text class="num gray">{{ locked }}</text><text>待解锁</text></KzCard>
      <KzCard class="stat"><text class="num">{{ certificates.length }}</text><text>全部</text></KzCard>
    </view>
    <view class="list">
      <KzCard v-for="cert in certificates" :key="cert.id" class="cert">
        <view class="seal">
          <image src="/static/legacy/certificate-assets/images/gold-small-seal.png" mode="aspectFit" />
        </view>
        <view>
          <text class="title">{{ cert.title }}</text>
          <text class="desc">{{ cert.description || '完成真实反馈和实拍上传后解锁' }}</text>
          <text class="progress">进度 {{ cert.progress || 0 }}/{{ cert.requiredCount || 3 }}</text>
        </view>
        <StatusTag :status="cert.status" />
      </KzCard>
    </view>
  </view>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import KzCard from '../../components/KzCard.vue'
import KzHeader from '../../components/KzHeader.vue'
import StatusTag from '../../components/StatusTag.vue'
import { getCertificates, type Certificate } from '../../api/dui'
import { toast } from '../../utils/nativeData'

const certificates = ref<Certificate[]>([])
onShow(load)
const unlocked = computed(() => certificates.value.filter(item => item.status === 'unlocked' || item.status === 'approved').length)
const locked = computed(() => Math.max(certificates.value.length - unlocked.value, 0))

async function load() {
  try {
    certificates.value = await getCertificates()
  } catch {
    toast('证书加载失败')
  }
}
</script>

<style scoped>
.stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12rpx; margin-bottom: 22rpx; }
.stat { min-height: 132rpx; text-align: center; color: #75675f; font-size: 24rpx; background: rgba(255,255,255,.94); }
.num { display: block; color: #ef4f52; font-size: 42rpx; font-weight: 950; margin-bottom: 8rpx; }
.gray { color: #73787d; }
.list { display: grid; gap: 16rpx; }
.cert {
  position: relative;
  min-height: 180rpx;
  display: grid;
  grid-template-columns: 86rpx minmax(0, 1fr) auto;
  gap: 18rpx;
  align-items: flex-start;
  background:
    radial-gradient(circle at 94% 18%, rgba(246,190,73,.18), transparent 150rpx),
    linear-gradient(135deg, #fffdf8, #fff3df);
}
.seal {
  width: 76rpx;
  height: 76rpx;
  border-radius: 50%;
  background: #fff7e6;
  display: flex;
  align-items: center;
  justify-content: center;
}
.seal image { width: 58rpx; height: 58rpx; }
.title { display: block; color: #321f18; font-size: 32rpx; font-weight: 950; }
.desc { display: block; margin-top: 10rpx; color: #75675f; font-size: 25rpx; line-height: 1.45; }
.progress { display: block; margin-top: 10rpx; color: #a55b24; font-size: 24rpx; font-weight: 850; }
</style>
