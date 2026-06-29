<template>
  <view class="message-detail-page">
    <view class="detail-hero">
      <text class="eyebrow">看中小队</text>
      <text class="hero-title">消息详情</text>
      <text class="hero-subtitle">查看完整通知内容和后续操作</text>
    </view>

    <view class="detail-card">
      <view class="status-row">
        <view class="dot" :class="{ read: message?.isRead }" />
        <text>{{ message?.isRead ? '已读消息' : '未读消息' }}</text>
      </view>
      <text class="detail-title">{{ message?.title || '消息详情' }}</text>
      <text class="detail-content">{{ message?.content || '消息内容加载中' }}</text>
      <view class="meta">
        <text>消息类型</text>
        <text class="meta-value">{{ typeLabel(message?.type) }}</text>
      </view>
      <view class="meta">
        <text>接收时间</text>
        <text class="meta-value">{{ formatTime(message?.createdAt) }}</text>
      </view>
      <button class="primary-btn" @tap="goAction()">{{ actionText }}</button>
    </view>
  </view>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { onLoad } from '@dcloudio/uni-app'
import { getMessageDetail, markMessageRead, type Message } from '../../api/dui'
import { ApiError } from '../../api/request'
import { requireLogin, toast } from '../../utils/nativeData'

const id = ref(0)
const message = ref<Message | null>(null)

const actionText = computed(() => {
  const type = message.value?.type || ''
  if (type.includes('feedback')) return '查看反馈记录'
  if (type.includes('proof')) return '查看实拍记录'
  if (type.includes('recommend')) return '查看推荐记录'
  if (type.includes('review')) return '查看我的记录'
  if (type.includes('souvenir')) return '查看领取记录'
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
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin('/pages/messages/index')
    else toast('消息加载失败')
  }
}

function typeLabel(type?: string) {
  if (!type) return '小队通知'
  if (type.includes('feedback')) return '反馈通知'
  if (type.includes('proof')) return '实拍通知'
  if (type.includes('recommend')) return '推荐通知'
  if (type.includes('souvenir')) return '纪念品通知'
  if (type.includes('certificate')) return '证书通知'
  if (type.includes('review')) return '审核通知'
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
  if (type.includes('feedback')) uni.navigateTo({ url: '/pages/records/index?tab=feedback' })
  else if (type.includes('proof')) uni.navigateTo({ url: '/pages/records/index?tab=proof' })
  else if (type.includes('recommend')) uni.navigateTo({ url: '/pages/records/index?tab=recommend' })
  else if (type.includes('souvenir')) uni.navigateTo({ url: '/pages/records/index?tab=souvenir' })
  else if (type.includes('certificate')) uni.navigateTo({ url: '/pages/certificates/index' })
  else if (type.includes('review')) uni.navigateTo({ url: '/pages/records/index' })
  else {
    const pages = getCurrentPages()
    if (pages.length > 1) {
      uni.navigateBack({
        fail: () => {
          uni.reLaunch({ url: '/pages/messages/index' })
        }
      })
    } else {
      uni.reLaunch({ url: '/pages/messages/index' })
    }
  }
}
</script>

<style scoped>
.message-detail-page {
  min-height: 100vh;
  padding: 28rpx 28rpx calc(56rpx + env(safe-area-inset-bottom));
  background: linear-gradient(180deg, #fff8f2 0%, #fffdfb 54%, #fff7f1 100%);
  box-sizing: border-box;
  color: #321f18;
}

.detail-hero {
  display: flex;
  flex-direction: column;
  gap: 8rpx;
  padding: 20rpx 8rpx 28rpx;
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

.detail-card {
  width: 100%;
  padding: 28rpx;
  border: 1rpx solid #f0ded6;
  border-radius: 24rpx;
  box-shadow: 0 14rpx 34rpx rgba(98, 48, 28, .07);
  display: flex;
  flex-direction: column;
  gap: 22rpx;
  background:
    radial-gradient(circle at 92% 10%, rgba(255, 205, 188, .5), transparent 150rpx),
    rgba(255, 255, 255, .94);
  box-sizing: border-box;
}

.status-row {
  display: flex;
  align-items: center;
  gap: 14rpx;
  color: #8b7164;
  font-size: 24rpx;
}

.status-row text {
  color: #8b7164;
  font-size: 24rpx;
  line-height: 1.3;
}

.dot {
  flex: 0 0 16rpx;
  width: 16rpx;
  height: 16rpx;
  border-radius: 50%;
  background: #ef4f52;
  box-shadow: 0 0 0 8rpx #fff0ef;
}

.dot.read {
  background: #d7d0ca;
}

.detail-title {
  color: #321f18;
  font-size: 40rpx;
  line-height: 1.24;
  font-weight: 950;
  word-break: break-word;
}

.detail-content {
  color: #5f514a;
  font-size: 29rpx;
  line-height: 1.65;
  word-break: break-word;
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
  box-sizing: border-box;
}

.meta text {
  flex: 0 0 auto;
  color: #8c766c;
  font-size: 24rpx;
  line-height: 1.3;
}

.meta-value {
  flex: 1 !important;
  min-width: 0;
  color: #321f18;
  font-size: 25rpx;
  font-weight: 850;
  text-align: right;
  word-break: break-word;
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
