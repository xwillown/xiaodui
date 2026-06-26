<template>
  <view class="plain-page">
    <KzHeader title="消息详情" subtitle="查看完整通知内容" back />

    <KzCard class="detail-card">
      <view class="status-row">
        <view class="dot" :class="{ read: message?.isRead }" />
        <text>{{ message?.isRead ? '已读消息' : '未读消息' }}</text>
      </view>
      <text class="title">{{ message?.title || '消息详情' }}</text>
      <text class="content">{{ message?.content || '消息内容加载中' }}</text>
      <view class="meta">
        <text>消息类型</text>
        <b>{{ typeLabel(message?.type) }}</b>
      </view>
      <view class="meta">
        <text>接收时间</text>
        <b>{{ formatTime(message?.createdAt) }}</b>
      </view>
      <button class="primary-btn" @tap="goAction">{{ actionText }}</button>
    </KzCard>
  </view>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { onLoad } from '@dcloudio/uni-app'
import KzCard from '../../components/KzCard.vue'
import KzHeader from '../../components/KzHeader.vue'
import { getMessageDetail, markMessageRead, type Message } from '../../api/dui'
import { toast } from '../../utils/nativeData'

const id = ref(0)
const message = ref<Message | null>(null)

const actionText = computed(() => {
  const type = message.value?.type || ''
  if (type.includes('feedback')) return '查看产品反馈'
  if (type.includes('souvenir')) return '查看纪念品'
  if (type.includes('certificate')) return '查看证书'
  return '返回消息中心'
})

onLoad((query) => {
  id.value = Number(query?.id || 0)
  load()
})

async function load() {
  if (!id.value) return
  try {
    message.value = await markMessageRead(id.value)
    if (!message.value) message.value = await getMessageDetail(id.value)
  } catch {
    toast('消息加载失败')
  }
}

function typeLabel(type?: string) {
  if (!type) return '小队通知'
  if (type.includes('feedback')) return '反馈通知'
  if (type.includes('souvenir')) return '纪念品通知'
  if (type.includes('certificate')) return '证书通知'
  return '小队通知'
}

function formatTime(value?: string) {
  if (!value) return ''
  const date = new Date(value)
  if (Number.isNaN(date.getTime())) return value
  const pad = (num: number) => String(num).padStart(2, '0')
  return `${date.getFullYear()}-${pad(date.getMonth() + 1)}-${pad(date.getDate())} ${pad(date.getHours())}:${pad(date.getMinutes())}`
}

function goAction() {
  const type = message.value?.type || ''
  if (type.includes('feedback')) uni.navigateTo({ url: '/pages/feedback/index' })
  else if (type.includes('souvenir')) uni.navigateTo({ url: '/pages/souvenir/index' })
  else if (type.includes('certificate')) uni.navigateTo({ url: '/pages/certificates/index' })
  else uni.navigateBack()
}
</script>

<style scoped>
.detail-card {
  display: flex;
  flex-direction: column;
  gap: 22rpx;
  background:
    radial-gradient(circle at 92% 10%, rgba(255, 205, 188, .5), transparent 150rpx),
    rgba(255, 255, 255, .94);
}

.status-row {
  display: flex;
  align-items: center;
  gap: 14rpx;
  color: #8b7164;
  font-size: 24rpx;
}

.dot {
  width: 16rpx;
  height: 16rpx;
  border-radius: 50%;
  background: #ef4f52;
  box-shadow: 0 0 0 8rpx #fff0ef;
}

.dot.read {
  background: #d7d0ca;
}

.title {
  color: #321f18;
  font-size: 42rpx;
  line-height: 1.2;
  font-weight: 950;
}

.content {
  color: #5f514a;
  font-size: 29rpx;
  line-height: 1.65;
}

.meta {
  min-height: 68rpx;
  padding: 0 20rpx;
  border-radius: 14rpx;
  background: #fff8f4;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 18rpx;
}

.meta text {
  color: #8c766c;
  font-size: 24rpx;
}

.meta b {
  color: #321f18;
  font-size: 25rpx;
}

.primary-btn {
  height: 82rpx;
  border-radius: 999rpx;
  background: #ef4f52;
  color: #fff;
  font-size: 28rpx;
  font-weight: 900;
  display: flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
}

.primary-btn::after {
  border: 0;
}
</style>
