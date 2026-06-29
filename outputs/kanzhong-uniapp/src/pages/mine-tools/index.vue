<template>
  <view class="tools-page">
    <KzHeader title="管理与记录" subtitle="常用功能集中在这里" back />

    <view class="summary-card">
      <view class="summary-icon">
        <image src="/static/mine/icons/settings.png" mode="aspectFit" />
      </view>
      <view>
        <text>{{ user?.nickname || '小队成员' }}</text>
        <text>{{ roleLabel }} · 选择需要处理的事项</text>
      </view>
    </view>

    <view class="tool-list">
      <button v-if="canManage" class="tool-card" @tap="go(adminUrl)">
        <view class="tool-icon red">
          <image src="/static/mine/icons/settings.png" mode="aspectFit" />
        </view>
        <view class="tool-copy">
          <text>{{ isAdmin ? '管理后台' : '小队管理' }}</text>
          <text>{{ isAdmin ? '产品、小队、纪念品、规则和用户' : '产品、活动、纪念品' }}</text>
        </view>
        <text class="arrow">〉</text>
      </button>

      <button v-if="canManage" class="tool-card" @tap="go('/pages/captain/index?tab=photo')">
        <view class="tool-icon pink">
          <image src="/static/mine/icons/shield-star.png" mode="aspectFit" />
        </view>
        <view class="tool-copy">
          <text>形象照</text>
          <text>选择、添加和管理自己的形象照</text>
        </view>
        <text class="arrow">〉</text>
      </button>

      <button class="tool-card warm" @tap="go('/pages/records/index')">
        <view class="tool-icon gold">
          <image src="/static/mine/icons/task-receipt.png" mode="aspectFit" />
        </view>
        <view class="tool-copy">
          <text>我的记录</text>
          <text>反馈、实拍、推荐和纪念品进度</text>
        </view>
        <text class="arrow gold-arrow">〉</text>
      </button>
    </view>
  </view>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import KzHeader from '../../components/KzHeader.vue'
import { getCachedUser } from '../../api/request'
import type { User } from '../../api/dui'

const user = ref<User | null>(getCachedUser<User>())
const isAdmin = computed(() => user.value?.role === 'admin')
const canManage = computed(() => user.value?.role === 'admin' || user.value?.role === 'captain')
const adminUrl = computed(() => isAdmin.value ? '/pages/admin-teams/index' : '/pages/admin-teams/index?tab=products')
const roleLabel = computed(() => {
  if (user.value?.role === 'admin') return '管理员'
  if (user.value?.role === 'captain') return '队长'
  return '小队成员'
})

function go(url: string) {
  uni.navigateTo({ url })
}
</script>

<style scoped>
.tools-page {
  min-height: 100vh;
  padding: 26rpx 24rpx calc(80rpx + env(safe-area-inset-bottom));
  background:
    radial-gradient(circle at 90% 90rpx, rgba(255, 210, 198, .58), transparent 240rpx),
    linear-gradient(180deg, #fff8f3, #fffdfb 52%, #fff7f1);
  color: #2d1710;
}

.summary-card,
.tool-card {
  border: 1rpx solid #f0ded6;
  border-radius: 18rpx;
  background: rgba(255, 255, 255, .94);
  box-shadow: 0 12rpx 34rpx rgba(110, 52, 27, .07);
}

.summary-card {
  margin-top: 18rpx;
  padding: 24rpx;
  display: grid;
  grid-template-columns: 76rpx minmax(0, 1fr);
  gap: 18rpx;
  align-items: center;
}

.summary-icon,
.tool-icon {
  display: flex;
  align-items: center;
  justify-content: center;
}

.summary-icon {
  width: 76rpx;
  height: 76rpx;
  border-radius: 24rpx;
  background: #ff6266;
}

.summary-icon image,
.tool-icon image {
  width: 38rpx;
  height: 38rpx;
  filter: brightness(0) invert(1);
}

.summary-card view:last-child {
  min-width: 0;
  display: grid;
  gap: 8rpx;
}

.summary-card text:first-child {
  color: #2d1710;
  font-size: 32rpx;
  font-weight: 950;
  line-height: 1.2;
}

.summary-card text:last-child {
  color: #7d6b62;
  font-size: 24rpx;
  line-height: 1.4;
}

.tool-list {
  margin-top: 22rpx;
  display: grid;
  gap: 16rpx;
}

.tool-card {
  min-height: 126rpx;
  padding: 20rpx 22rpx;
  display: grid;
  grid-template-columns: 64rpx minmax(0, 1fr) 32rpx;
  gap: 18rpx;
  align-items: center;
  text-align: left;
  box-sizing: border-box;
}

.tool-card::after {
  border: 0;
}

.tool-icon {
  width: 64rpx;
  height: 64rpx;
  border-radius: 20rpx;
}

.tool-icon.red {
  background: #ff6266;
}

.tool-icon.pink {
  background: #ef6b75;
}

.tool-icon.gold {
  background: #e9a73f;
}

.tool-card.warm {
  border-color: rgba(230, 199, 139, .85);
  background: linear-gradient(135deg, #fffaf0 0%, #fff7e8 100%);
}

.tool-copy {
  min-width: 0;
  display: grid;
  gap: 8rpx;
}

.tool-copy text:first-child {
  color: #2d1710;
  font-size: 30rpx;
  font-weight: 950;
  line-height: 1.2;
}

.tool-copy text:last-child {
  color: #8a7469;
  font-size: 23rpx;
  line-height: 1.35;
}

.arrow {
  color: #d95d5f;
  font-size: 34rpx;
  font-weight: 950;
}

.gold-arrow {
  color: #c78a2f;
}
</style>
