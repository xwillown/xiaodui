<template>
  <view class="messages-page">
    <view class="messages-hero">
      <text class="eyebrow">看中小队</text>
      <text class="hero-title">消息中心</text>
      <text class="hero-subtitle">审核结果、补充提醒和小队通知都会在这里更新</text>
    </view>

    <view class="message-list">
      <view v-for="message in messages" :key="message.id" class="message-card" @tap="openDetail(message)">
        <view class="message-dot" :class="{ read: message.isRead }" />
        <view class="message-copy">
          <view class="message-title-row">
            <text class="message-title">{{ message.title }}</text>
            <text v-if="!message.isRead" class="unread-badge">未读</text>
          </view>
          <text class="message-content">{{ message.content }}</text>
          <text class="message-time">{{ formatTime(message.createdAt) }}</text>
        </view>
        <text class="message-arrow">〉</text>
      </view>

      <view v-if="!messages.length" class="empty-card">
        <view class="empty-copy">
          <text class="empty-title">暂无消息</text>
          <text class="empty-content">审核结果、领取进度和证书提醒会出现在这里。</text>
        </view>
        <button class="refresh-btn" @tap="load()">刷新</button>
      </view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import { getMessages, type Message } from '../../api/dui'
import { ApiError } from '../../api/request'
import { requireLogin, toast } from '../../utils/nativeData'

const messages = ref<Message[]>([])
onShow(load)

async function load() {
  try {
    messages.value = await getMessages()
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin('/pages/messages/index')
    else toast('消息加载失败')
  }
}

function openDetail(message: Message) {
  uni.navigateTo({ url: `/pages/messages/detail?id=${message.id}` })
}

function formatTime(value?: string) {
  if (!value) return ''
  const date = new Date(value)
  if (Number.isNaN(date.getTime())) return value
  const pad = (num: number) => String(num).padStart(2, '0')
  return `${date.getFullYear()}-${pad(date.getMonth() + 1)}-${pad(date.getDate())} ${pad(date.getHours())}:${pad(date.getMinutes())}`
}
</script>

<style scoped>
.messages-page {
  min-height: 100vh;
  padding: 28rpx 28rpx calc(56rpx + env(safe-area-inset-bottom));
  background: linear-gradient(180deg, #fff8f2 0%, #fffdfb 54%, #fff7f1 100%);
  box-sizing: border-box;
  color: #321f18;
}

.messages-hero {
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

.message-list {
  display: flex;
  flex-direction: column;
  gap: 16rpx;
}

.message-card {
  width: 100%;
  min-height: 148rpx;
  padding: 24rpx;
  border: 1rpx solid #f0ded6;
  border-radius: 22rpx;
  background: rgba(255, 255, 255, .96);
  box-shadow: 0 14rpx 34rpx rgba(98, 48, 28, .07);
  display: flex;
  align-items: flex-start;
  gap: 18rpx;
  box-sizing: border-box;
}

.message-dot {
  flex: 0 0 16rpx;
  width: 16rpx;
  height: 16rpx;
  margin-top: 14rpx;
  border-radius: 50%;
  background: #ef4f52;
  box-shadow: 0 0 0 8rpx #fff0ef;
}

.message-dot.read {
  background: #d7d0ca;
  box-shadow: 0 0 0 8rpx #f3eee9;
}

.message-copy {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 8rpx;
}

.message-title-row {
  display: flex;
  align-items: center;
  gap: 10rpx;
  min-width: 0;
}

.message-title {
  flex: 1;
  min-width: 0;
  color: #321f18;
  font-size: 30rpx;
  font-weight: 950;
  line-height: 1.32;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.unread-badge {
  flex: 0 0 auto;
  padding: 4rpx 12rpx;
  border-radius: 999rpx;
  background: #fff0ef;
  color: #ef4f52;
  font-size: 20rpx;
  font-weight: 900;
  line-height: 1.2;
}

.message-content {
  width: 100%;
  color: #75675f;
  font-size: 25rpx;
  line-height: 1.45;
  word-break: break-word;
}

.message-time {
  color: #a79a94;
  font-size: 22rpx;
  line-height: 1.3;
}

.message-arrow {
  flex: 0 0 26rpx;
  align-self: center;
  color: #a88778;
  font-size: 30rpx;
  line-height: 1;
}

.empty-card {
  min-height: 180rpx;
  padding: 24rpx;
  border: 1rpx solid #f0ded6;
  border-radius: 22rpx;
  background: rgba(255, 255, 255, .96);
  box-shadow: 0 14rpx 34rpx rgba(98, 48, 28, .07);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 18rpx;
  box-sizing: border-box;
}

.empty-copy {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 10rpx;
}

.empty-title {
  color: #321f18;
  font-size: 30rpx;
  font-weight: 950;
}

.empty-content {
  color: #75675f;
  font-size: 25rpx;
  line-height: 1.45;
}

.refresh-btn {
  flex: 0 0 150rpx;
  height: 62rpx;
  padding: 0;
  border-radius: 999rpx;
  background: #fff0ef;
  color: #9a5b43;
  font-size: 24rpx;
  font-weight: 900;
  line-height: 62rpx;
  display: flex;
  align-items: center;
  justify-content: center;
}

.refresh-btn::after {
  border: 0;
}
</style>
