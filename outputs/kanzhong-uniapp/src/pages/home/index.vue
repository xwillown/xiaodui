<template>
  <view class="home-page">
    <view class="topbar">
      <view class="brand">
        <image class="brand-logo" src="/static/legacy/home-assets/images/brand-heart.png" mode="aspectFit" />
        <view>
          <text class="brand-name">看中小队</text>
          <text class="brand-sub">一起选好物</text>
        </view>
      </view>
      <view class="top-actions">
        <button class="bell" @tap="go('/pages/messages/index')">
          <image src="/static/legacy/home-assets/icons/bell.svg" mode="aspectFit" />
          <text>3</text>
        </button>
        <button class="rule-btn" @tap="go('/pages/rules/index')">
          <image src="/static/legacy/home-assets/icons/info.svg" mode="aspectFit" />
          <text>规则说明</text>
        </button>
      </view>
    </view>

    <view class="hero">
      <text class="hero-title">选一个熟悉的带头人加入</text>
      <text class="hero-copy">跟着小队一起推荐好物、写真反馈，解锁证书和小队纪念品。</text>
    </view>

    <view class="benefits">
      <view v-for="item in benefits" :key="item.title" class="benefit">
        <view class="benefit-icon">
          <image :src="item.icon" mode="aspectFit" />
        </view>
        <view>
          <text class="benefit-title">{{ item.title }}</text>
          <text class="benefit-sub">{{ item.sub }}</text>
        </view>
      </view>
    </view>

    <view class="souvenir" @tap="go('/pages/souvenir/index')">
      <image class="souvenir-bg" src="/static/legacy/home-assets/images/souvenir-banner.png" mode="aspectFill" />
      <view class="souvenir-copy">
        <view class="kicker">
          <image src="/static/legacy/home-assets/icons/feature-gift.png" mode="aspectFit" />
          <text>本月小队纪念品</text>
        </view>
        <text class="souvenir-title">{{ souvenir?.name || '小凤小队 · 暖心纪念杯' }}</text>
        <text class="souvenir-sub">{{ souvenir?.description || '完成真实反馈，领取专属纪念品' }}</text>
        <button class="outline-pill">查看领取条件 〉</button>
      </view>
    </view>

    <view class="section-head">
      <text>选择你想加入的小队</text>
      <text class="hint">可同时加入多个小队</text>
    </view>

    <view class="team-grid">
      <view v-for="(team, index) in teams" :key="team.id" class="team-card" :class="{ joined: isJoined(team) }">
        <text v-if="isJoined(team)" class="joined-badge">已加入</text>
        <view class="team-main">
          <image class="team-avatar" :src="homeAvatar(index)" mode="aspectFill" />
          <view class="team-info">
            <view class="team-name-row">
              <text class="team-name">{{ team.name }}</text>
              <text class="leader-tag">♛ 队长</text>
            </view>
            <text class="pool-label">本月奖励池</text>
            <text class="money">¥{{ Number(team.bonusPool || 0).toLocaleString() }}</text>
          </view>
        </view>
        <view class="team-meta">
          <text>♧ {{ Number(team.memberCount || 0) }}人加入</text>
          <text>✩ {{ Number(team.activeProducts || 0) || defaultActive(index) }}/10 本月活动</text>
        </view>
        <button class="join-btn" @tap="handleTeam(team)">{{ isJoined(team) ? '已加入' : '加入小队' }}</button>
      </view>
    </view>

    <button class="more-btn" @tap="go('/pages/team/index')">查看全部带头人⌄</button>

    <view class="rule-card" @tap="go('/pages/rules/index')">
      <image src="/static/legacy/home-assets/icons/rule-shield.png" mode="aspectFit" />
      <view class="rule-copy">
        <text class="rule-title">产品归属规则</text>
        <text class="rule-sub">同一产品只能在一个小队录入，已被其他小队录入的产品，无法重复录入。</text>
      </view>
      <text class="rule-link">去了解 〉</text>
    </view>

  </view>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import { getBootstrap, joinTeam, leaveTeam, type SouvenirClaim, type Team } from '../../api/dui'
import { ApiError } from '../../api/request'
import { requireLogin, toast } from '../../utils/nativeData'

const teams = ref<Team[]>([])
const souvenir = ref<SouvenirClaim | null>(null)

const benefits = [
  { title: '小队奖励池', sub: '每月分配', icon: '/static/legacy/home-assets/icons/feature-pool.png' },
  { title: '荣誉证书', sub: '队长认可', icon: '/static/legacy/home-assets/icons/feature-cert.png' },
  { title: '小队纪念品', sub: '专属礼遇', icon: '/static/legacy/home-assets/icons/feature-gift.png' }
]

const avatarFiles = [
  'leader-xiaofeng.png',
  'leader-jinge.png',
  'leader-najie.png',
  'leader-pangayi.png',
  'leader-zhouayi.png',
  'leader-hongjie.png',
  'leader-xuhong.png',
  'leader-lengmei.png'
]

onShow(load)

async function load() {
  try {
    const data = await getBootstrap()
    teams.value = data.teams || []
    souvenir.value = data.souvenirs?.[0] || null
  } catch {
    toast('数据加载失败')
  }
}

function homeAvatar(index: number) {
  return `/static/legacy/home-assets/images/${avatarFiles[index % avatarFiles.length]}`
}

function defaultActive(index: number) {
  return [6, 5, 7, 6, 5, 6, 4, 5][index % 8]
}

async function handleTeam(team: Team) {
  if (isJoined(team)) {
    uni.showModal({
      title: '退出小队',
      content: `确定退出${team.name}吗？`,
      confirmText: '退出',
      confirmColor: '#ef4f52',
      success: async (res) => {
        if (!res.confirm) return
        try {
          await leaveTeam(team.id)
          toast('已退出小队')
          await load()
        } catch (error) {
          if (error instanceof ApiError && error.statusCode === 401) requireLogin()
          else toast('退出失败')
        }
      }
    })
    return
  }
  try {
    await joinTeam(team.id)
    toast('已加入小队')
    await load()
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin()
    else toast('加入失败')
  }
}

function isJoined(team: Team) {
  return Number(team.joined) === 1 || Boolean(team.role)
}

function go(url: string) {
  if (isTabPage(url)) uni.switchTab({ url: stripQuery(url) })
  else uni.navigateTo({ url })
}

function isTabPage(url: string) {
  return ['/pages/home/index', '/pages/team/index', '/pages/product/index', '/pages/mine/index'].includes(stripQuery(url))
}

function stripQuery(url: string) {
  return url.split('?')[0]
}
</script>

<style scoped>
.home-page {
  min-height: 100vh;
  padding: 28rpx 28rpx calc(160rpx + env(safe-area-inset-bottom));
  background:
    radial-gradient(circle at 88% 150rpx, rgba(255, 205, 188, .72), transparent 240rpx),
    linear-gradient(180deg, #fff8f3 0%, #fffdfb 54%, #fffaf6 100%);
  color: #2d1710;
}

.topbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 18rpx;
}

.brand {
  display: flex;
  align-items: center;
  gap: 10rpx;
  min-width: 0;
}

.brand-logo {
  width: 52rpx;
  height: 52rpx;
}

.brand-name,
.brand-sub {
  display: block;
  line-height: 1.1;
}

.brand-name {
  font-size: 34rpx;
  font-weight: 950;
}

.brand-sub {
  margin-top: 4rpx;
  color: #6a4f45;
  font-size: 22rpx;
}

.top-actions {
  display: flex;
  align-items: center;
  gap: 14rpx;
}

.bell {
  position: relative;
  width: 72rpx;
  height: 72rpx;
  border-radius: 50%;
  background: rgba(255, 255, 255, .74);
  border: 1rpx solid #f1dfd7;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: visible;
}

.bell image {
  width: 38rpx;
  height: 38rpx;
}

.bell text {
  position: absolute;
  right: 2rpx;
  top: 2rpx;
  min-width: 30rpx;
  height: 30rpx;
  padding: 0 6rpx;
  border-radius: 999rpx;
  background: #ff5a58;
  border: 3rpx solid #fff;
  box-sizing: border-box;
  color: #fff;
  font-size: 17rpx;
  font-weight: 900;
  display: flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
  box-shadow: 0 4rpx 10rpx rgba(255, 90, 88, .28);
}

.rule-btn {
  height: 68rpx;
  padding: 0 22rpx;
  border-radius: 999rpx;
  background: rgba(245, 236, 231, .9);
  display: flex;
  align-items: center;
  gap: 8rpx;
  color: #4a2c22;
  font-size: 27rpx;
  font-weight: 850;
}

.rule-btn image {
  width: 32rpx;
  height: 32rpx;
}

.hero {
  margin-top: 58rpx;
}

.hero-title {
  display: block;
  max-width: 620rpx;
  font-size: 52rpx;
  line-height: 1.18;
  font-weight: 950;
  color: #3b170e;
}

.hero-copy {
  display: block;
  margin-top: 28rpx;
  max-width: 550rpx;
  color: #6e5e57;
  font-size: 30rpx;
  line-height: 1.65;
}

.benefits {
  margin-top: 42rpx;
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 20rpx;
}

.benefit {
  min-width: 0;
  display: flex;
  align-items: center;
  gap: 12rpx;
}

.benefit-icon {
  width: 68rpx;
  height: 68rpx;
  border-radius: 50%;
  border: 1rpx solid #f2d7c5;
  background: #fff;
  display: flex;
  align-items: center;
  justify-content: center;
  flex: 0 0 auto;
}

.benefit-icon image {
  width: 42rpx;
  height: 42rpx;
}

.benefit-title,
.benefit-sub {
  display: block;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.benefit-title {
  font-size: 27rpx;
  font-weight: 900;
}

.benefit-sub {
  margin-top: 6rpx;
  color: #756860;
  font-size: 23rpx;
}

.souvenir {
  position: relative;
  margin-top: 36rpx;
  min-height: 238rpx;
  border-radius: 20rpx;
  border: 1rpx solid #f2d6c5;
  overflow: hidden;
  background: #fff5eb;
}

.souvenir-bg {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
}

.souvenir-copy {
  position: relative;
  z-index: 1;
  width: 54%;
  min-height: 238rpx;
  padding: 24rpx;
  background: linear-gradient(90deg, rgba(255, 248, 240, .96) 0%, rgba(255, 248, 240, .82) 76%, rgba(255, 248, 240, 0) 100%);
}

.kicker {
  display: flex;
  align-items: center;
  gap: 8rpx;
  color: #a75b22;
  font-size: 23rpx;
  font-weight: 850;
}

.kicker image {
  width: 28rpx;
  height: 28rpx;
}

.souvenir-title {
  display: block;
  margin-top: 16rpx;
  color: #7a2d1f;
  font-size: 31rpx;
  line-height: 1.18;
  font-weight: 950;
  max-height: 76rpx;
  overflow: hidden;
}

.souvenir-sub {
  display: block;
  margin-top: 12rpx;
  color: #744a3c;
  font-size: 23rpx;
  line-height: 1.28;
  max-height: 60rpx;
  overflow: hidden;
}

.outline-pill {
  margin-top: 14rpx;
  margin-left: 0;
  margin-right: 0;
  width: 282rpx;
  max-width: 100%;
  height: 52rpx;
  padding: 0 16rpx;
  border-radius: 999rpx;
  border: 1rpx solid #b98255;
  color: #9c572e;
  font-size: 22rpx;
  font-weight: 850;
  background: rgba(255, 250, 246, .75);
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.section-head {
  margin: 40rpx 0 20rpx;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 18rpx;
}

.section-head text:first-child {
  font-size: 34rpx;
  font-weight: 950;
}

.hint {
  color: #8d827d;
  font-size: 25rpx;
}

.team-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 18rpx;
}

.team-card {
  position: relative;
  min-height: 276rpx;
  padding: 20rpx 20rpx 24rpx;
  border-radius: 18rpx;
  border: 1rpx solid #f0ded6;
  background: rgba(255, 255, 255, .92);
  box-shadow: 0 10rpx 28rpx rgba(112, 54, 30, .06);
}

.team-card.joined {
  border-color: #ff8c87;
  background: linear-gradient(180deg, rgba(255, 240, 239, .96), rgba(255, 255, 255, .95));
  box-shadow: 0 12rpx 30rpx rgba(239, 79, 82, .12);
}

.joined-badge {
  position: absolute;
  right: 18rpx;
  top: 18rpx;
  height: 34rpx;
  padding: 0 14rpx;
  border-radius: 999rpx;
  background: #fff0ef;
  color: #ef4f52;
  font-size: 19rpx;
  font-weight: 900;
  line-height: 34rpx;
}

.team-main {
  display: flex;
  gap: 16rpx;
  min-width: 0;
}

.team-avatar {
  width: 96rpx;
  height: 96rpx;
  border-radius: 50%;
  flex: 0 0 auto;
}

.team-info {
  min-width: 0;
  flex: 1;
}

.team-name-row {
  display: flex;
  align-items: flex-start;
  gap: 8rpx;
  min-width: 0;
}

.team-name {
  min-width: 0;
  flex: 1;
  max-width: none;
  overflow: visible;
  text-overflow: clip;
  white-space: normal;
  word-break: break-all;
  line-height: 1.2;
  font-size: 29rpx;
  font-weight: 950;
}

.leader-tag {
  flex: 0 0 auto;
  margin-top: 2rpx;
  color: #d99032;
  background: #fff5df;
  border-radius: 8rpx;
  padding: 4rpx 8rpx;
  font-size: 21rpx;
  font-weight: 850;
}

.pool-label {
  display: block;
  margin-top: 12rpx;
  color: #6f625b;
  font-size: 23rpx;
}

.money {
  display: block;
  margin-top: 4rpx;
  color: #ff514c;
  font-size: 34rpx;
  line-height: 1;
  font-weight: 950;
}

.team-meta {
  margin-top: 18rpx;
  padding-right: 142rpx;
  display: flex;
  flex-direction: column;
  gap: 6rpx;
  color: #77706c;
  font-size: 22rpx;
  min-height: 64rpx;
}

.team-meta text {
  display: block;
  max-width: 100%;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.join-btn {
  position: absolute;
  right: 20rpx;
  bottom: 24rpx;
  width: 126rpx;
  height: 54rpx;
  padding: 0;
  border-radius: 999rpx;
  background: linear-gradient(135deg, #ff6e68, #ff4248);
  color: #fff;
  font-size: 23rpx;
  font-weight: 900;
  box-shadow: 0 10rpx 20rpx rgba(239, 79, 82, .2);
  display: flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
}

.team-card.joined .join-btn {
  border: 1rpx solid #ffb8b4;
  background: #fff0ef;
  color: #ef4f52;
  box-shadow: none;
}

.more-btn {
  width: 100%;
  max-width: 640rpx;
  height: 64rpx;
  min-width: 340rpx;
  margin: 22rpx auto 0;
  padding: 0 34rpx;
  border-radius: 999rpx;
  border: 1rpx solid #eac6b5;
  background: #fff8f4;
  color: #8c563a;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 26rpx;
  font-weight: 800;
  line-height: 1;
  box-sizing: border-box;
  overflow: hidden;
  text-decoration: none;
  outline: none;
}

.more-btn::after {
  border: 0;
}

.more-btn:active {
  background: #fff0e8;
}

.rule-card {
  margin-top: 26rpx;
  min-height: 132rpx;
  padding: 22rpx;
  display: grid;
  grid-template-columns: 72rpx minmax(0, 1fr) auto;
  gap: 18rpx;
  align-items: center;
  border-radius: 18rpx;
  background: #f3fae7;
}

.rule-card image {
  width: 72rpx;
  height: 72rpx;
}

.rule-title {
  display: block;
  color: #321f18;
  font-size: 28rpx;
  font-weight: 950;
}

.rule-sub {
  display: block;
  margin-top: 8rpx;
  color: #6f6a5d;
  font-size: 23rpx;
  line-height: 1.35;
}

.rule-link {
  color: #69a12c;
  font-size: 25rpx;
  font-weight: 850;
  white-space: nowrap;
}
</style>
