<template>
  <view class="plain-page">
    <KzHeader title="消息中心" subtitle="审核结果、补充提醒和小队通知" back />
    <view class="list">
      <KzCard v-for="message in messages" :key="message.id" class="message" @tap="openDetail(message)">
        <view class="dot" :class="{ read: message.isRead }" />
        <view class="copy">
          <text class="title">{{ message.title }}</text>
          <text class="content">{{ message.content }}</text>
          <text class="time">{{ formatTime(message.createdAt) }}</text>
        </view>
        <text class="arrow">〉</text>
      </KzCard>
    </view>
  </view>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import KzCard from '../../components/KzCard.vue'
import KzHeader from '../../components/KzHeader.vue'
import { getMessages, type Message } from '../../api/dui'
import { toast } from '../../utils/nativeData'

const messages = ref<Message[]>([])
onShow(load)

async function load() {
  try {
    messages.value = await getMessages()
  } catch {
    toast('消息加载失败')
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
.list { display: grid; gap: 16rpx; }
.message {
  min-height: 142rpx;
  display: grid;
  grid-template-columns: 18rpx minmax(0, 1fr) 28rpx;
  gap: 16rpx;
  align-items: flex-start;
  background: rgba(255,255,255,.94);
}
.dot { width: 16rpx; height: 16rpx; margin-top: 13rpx; border-radius: 50%; background: #ef4f52; box-shadow: 0 0 0 8rpx #fff0ef; }
.dot.read { background: #d7d0ca; }
.copy { min-width: 0; }
.title { display: block; color: #321f18; font-size: 30rpx; font-weight: 950; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.content { display: block; margin-top: 8rpx; color: #75675f; font-size: 25rpx; line-height: 1.45; }
.time { display: block; margin-top: 8rpx; color: #a79a94; font-size: 22rpx; }
.arrow { align-self: center; color: #a88778; font-size: 30rpx; }
</style>
