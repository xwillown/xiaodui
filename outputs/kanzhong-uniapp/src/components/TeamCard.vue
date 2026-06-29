<template>
  <KzCard class="team-card" :class="{ joined: team.joined || team.role }">
    <view class="top">
      <image class="avatar" :src="avatar" mode="aspectFill" />
      <view class="main">
        <view class="name-line">
          <text class="name">{{ team.name }}</text>
          <StatusTag :text="team.role === 'leader' || team.role === 'captain' ? '队长' : team.joined ? '队员' : '可加入'" :status="team.joined ? 'approved' : 'collecting'" />
        </view>
        <text class="slogan">{{ team.slogan || '一起推荐好物，认真反馈拿认可' }}</text>
      </view>
    </view>
    <view class="stats">
      <view class="stat">
        <text>奖励池</text>
        <text class="strong red">¥{{ Number(team.bonusPool || 0).toFixed(0) }}</text>
      </view>
      <view class="stat">
        <text>队员</text>
        <text class="strong">{{ Number(team.memberCount || 0) }}</text>
      </view>
      <view class="stat">
        <text>对外展示产品</text>
        <text class="strong">{{ Number(team.activeProducts || 0) }}/{{ Number(team.monthlyProductLimit || 10) }}</text>
      </view>
      <view class="stat">
        <text>我的排名</text>
        <text class="strong">{{ team.ranking || '-' }}</text>
      </view>
    </view>
    <view class="actions">
      <button class="ghost-btn" @tap="$emit('detail', team)">查看详情</button>
      <button class="primary-btn" @tap="$emit('action', team)">{{ team.joined ? '进入小队' : '加入小队' }}</button>
    </view>
  </KzCard>
</template>

<script setup lang="ts">
import KzCard from './KzCard.vue'
import StatusTag from './StatusTag.vue'
import type { Team } from '../api/dui'

defineProps<{
  team: Team
  avatar: string
}>()

defineEmits<{
  action: [team: Team]
  detail: [team: Team]
}>()
</script>

<style scoped>
:host { display: block; width: 100%; }
.team-card { position: relative; display: block; width: 100%; overflow: hidden; }
.team-card.joined {
  border-color: #ffaaa5;
  background: #fffaf8;
  box-shadow: 0 12rpx 28rpx rgba(239, 79, 82, .1);
}
.top { display: flex; gap: 18rpx; align-items: center; }
.avatar { width: 104rpx; height: 104rpx; border-radius: 50%; flex: 0 0 auto; }
.main { min-width: 0; flex: 1; }
.name-line { display: flex; align-items: center; gap: 12rpx; flex-wrap: wrap; }
.name { font-size: 34rpx; font-weight: 950; color: #332019; }
.slogan { display: block; margin-top: 8rpx; color: #75675f; font-size: 25rpx; line-height: 1.45; }
.stats { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 8rpx; margin-top: 24rpx; padding-top: 20rpx; border-top: 1rpx solid #f0ded6; }
.stat { min-width: 0; text-align: center; color: #83736b; font-size: 22rpx; }
.strong { display: block; margin-top: 8rpx; color: #321f18; font-size: 30rpx; font-weight: 950; }
.red { color: #ef4f52; }
.actions { display: grid; grid-template-columns: 1fr 1fr; gap: 16rpx; margin-top: 22rpx; }
.team-card.joined .primary-btn {
  background: #fff0ef;
  color: #ef4f52;
  box-shadow: none;
}
</style>
