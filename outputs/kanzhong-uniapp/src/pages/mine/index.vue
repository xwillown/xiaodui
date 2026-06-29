<template>
  <view class="mine-page">
    <view v-if="hasToken" class="mine-top">
      <view>
        <text class="page-title">我的小队身份</text>
        <view class="subtitle"><i /><text>一起选好物，一起被看见</text><image src="/static/mine/icons/heart-soft.png" mode="aspectFit" /></view>
      </view>
      <button class="bell" @tap="go('/pages/messages/index')">
        <image src="/static/mine/icons/bell.png" mode="aspectFit" />
        <text v-if="unreadCount">{{ unreadCount > 99 ? '99+' : unreadCount }}</text>
      </button>
    </view>

    <block v-if="!hasToken">
      <view class="auth-banner">
        <image class="auth-banner-bg" src="/static/login/invite-banner.png" mode="aspectFill" />
        <view class="auth-banner-copy">
          <text class="auth-banner-kicker">看中小队</text>
          <text class="auth-banner-title">贵宾请进</text>
          <text class="auth-banner-sub">大家都在等待中</text>
        </view>
      </view>

      <view class="auth-card">
        <view class="auth-tabs">
          <button :class="{ active: authMode === 'login' }" @tap="setAuthMode('login')">登录</button>
          <button :class="{ active: authMode === 'register' }" @tap="setAuthMode('register')">注册</button>
        </view>

        <view class="auth-form">
          <view class="auth-input-row">
            <text>用户名</text>
            <input v-model="authForm.phone" maxlength="32" placeholder="请输入用户名" />
          </view>
          <view class="auth-input-row">
            <text>密码</text>
            <input v-model="authForm.password" password placeholder="至少 6 位" />
          </view>
          <view v-if="authMode === 'register'" class="auth-input-row">
            <text>昵称</text>
            <input v-model="authForm.nickname" placeholder="新用户可填" />
          </view>
          <view v-if="authMode === 'register'" class="auth-input-row">
            <text>邀请码</text>
            <input v-model="authForm.inviteCode" placeholder="新用户必填" />
          </view>
        </view>

        <view class="auth-agreement">
          <checkbox-group class="auth-toggle" @change="onAuthAgreementChange($event)">
            <label class="auth-label">
              <checkbox class="auth-checkbox" value="agree" color="#ef4f52" />
              <text>我已阅读并同意</text>
            </label>
          </checkbox-group>
          <button class="auth-link" @tap.stop="openAgreement('user')">《用户协议》</button>
          <button class="auth-link" @tap.stop="openAgreement('privacy')">《隐私政策》</button>
        </view>

        <button class="auth-submit" :disabled="authLoading" @tap="submitAuth()">
          {{ authLoading ? '处理中...' : authMode === 'login' ? '登录' : '注册' }}
        </button>
      </view>
    </block>

    <block v-else>
    <view class="profile-card">
      <view class="profile-head">
        <view class="avatar-entry" @tap="goLoginOrProfile()">
          <image class="avatar" :src="normalizeImageUrl(user.avatarUrl, '/static/mine/images/default-avatar.png')" mode="aspectFill" />
        </view>
        <view class="profile-copy">
          <view class="name-row">
            <text class="name">{{ user.nickname || '未登录用户' }}</text>
            <text class="verify">✓ 已认证</text>
          </view>
          <text class="bio">认真生活，热爱分享好物 ✎</text>
        </view>
      </view>
      <view class="stat-grid">
        <view v-for="item in stats" :key="item.label" class="stat">
          <image :src="item.icon" mode="aspectFit" />
          <text>{{ item.label }}</text>
          <b>{{ item.value }}</b>
        </view>
      </view>
    </view>

    <view v-if="claim" class="souvenir-card">
      <text class="souvenir-kicker">我的小队纪念品</text>
      <image class="confetti" src="/static/mine/icons/confetti-ribbon.png" mode="aspectFit" />
      <image class="souvenir-photo" :src="normalizeImageUrl(claim.imageUrl, '/static/mine/images/souvenir-cup.png')" mode="aspectFill" />
      <view class="souvenir-copy">
        <text class="souvenir-title">{{ claim.name || '小队纪念品' }}</text>
        <text class="limit">限量{{ claim.quotaTotal || 30 }}份</text>
        <view class="check"><image src="/static/mine/icons/check-circle.png" mode="aspectFit" /><text>领取状态：{{ claimStatusText(claim.status) }}</text></view>
        <text class="done">可在消息中心查看发放进度</text>
      </view>
      <view class="claim">
        <button @tap="go('/pages/souvenir/index')">查看详情</button>
        <text>剩余名额：{{ claim.quotaLeft || 0 }}份</text>
      </view>
    </view>

    <view class="section-head">
      <text>我的荣誉证书</text>
      <button @tap="go('/pages/certificates/index')">全部证书 〉</button>
    </view>
    <view v-if="certCards.length" class="cert-card">
      <scroll-view
        class="cert-scroll"
        scroll-x
        enable-flex
        show-scrollbar="false"
        :scroll-left="certScrollLeft"
        @touchstart="startCertDrag($event)"
        @touchmove.stop.prevent="moveCertDrag"
        @touchend="endCertDrag($event)"
        @mousedown="startCertDrag($event)"
        @mousemove="moveCertDrag($event)"
        @mouseup="endCertDrag($event)"
        @mouseleave="endCertDrag($event)"
      >
        <view class="cert-track">
          <view v-for="(cert, index) in certCards" :key="`${cert.title}-${index}`" class="cert" :class="cert.kind">
            <text class="cert-title">{{ cert.title }}</text>
            <text class="cert-team">{{ cert.team }}</text>
            <text class="cert-date">{{ cert.date }}</text>
            <image v-if="cert.kind === 'locked'" class="cert-lock" src="/static/mine/icons/certificate-lock.png" mode="aspectFit" />
          </view>
        </view>
      </scroll-view>
      <view class="dots"><i class="on" /><i /><i /></view>
    </view>
    <view v-else class="empty-card">
      <text>还没有获得证书</text>
      <button class="ghost-btn" @tap="go('/pages/feedback/index')">去提交反馈</button>
    </view>

    <view class="section-head">
      <text>本月待完成</text>
      <button>完成可获得贡献值和证书进度</button>
    </view>
    <view class="tasks-card">
      <view v-for="task in tasks" :key="task.title" class="task" @tap="go(task.url)">
        <image :src="task.icon" mode="aspectFit" />
        <view>
          <text class="task-title">{{ task.title }}</text>
          <text class="task-desc">{{ task.desc }}</text>
        </view>
        <text class="score">+{{ task.score }} 贡献值</text>
        <button>去完成</button>
      </view>
    </view>

    <view class="bottom-tools">
      <button class="bottom-tool-card" @tap="go('/pages/mine-tools/index')">
        <view class="bottom-tool-icon">
          <image src="/static/mine/icons/settings.png" mode="aspectFit" />
        </view>
        <view class="bottom-tool-copy">
          <text>管理与记录</text>
          <b>{{ user.role === 'admin' || user.role === 'captain' ? '后台、形象照、我的记录' : '反馈、实拍、纪念品进度' }}</b>
        </view>
        <text class="bottom-tool-arrow">〉</text>
      </button>
    </view>
    </block>

  </view>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import { getMineSummary, getUnreadMessageCount, login, register, type Certificate, type SouvenirClaim, type Team, type User } from '../../api/dui'
import { ApiError, getCachedUser, getToken, setSession } from '../../api/request'
import { normalizeImageUrl, toast } from '../../utils/nativeData'

const defaultUser: User = { id: 0, nickname: '未登录用户', levelName: '体验会员', role: 'member' }
const user = ref<User>(getCachedUser<User>() || defaultUser)
const teams = ref<Team[]>([])
const certificates = ref<Certificate[]>([])
const claims = ref<SouvenirClaim[]>([])
const unreadCount = ref(0)
const hasToken = ref(Boolean(getToken()))
const authMode = ref<'login' | 'register'>('login')
const authAgreementAccepted = ref(false)
const authLoading = ref(false)
const authForm = ref({
  phone: '',
  password: '',
  nickname: '',
  inviteCode: ''
})
const certScrollLeft = ref(0)
const certDrag = ref({ active: false, startX: 0, startLeft: 0 })

const tasks = [
  { title: '写1条真实反馈', desc: '分享你的使用感受和真实体验', score: 20, icon: '/static/mine/icons/task-feedback.png', url: '/pages/feedback/index' },
  { title: '上传产品实拍', desc: '拍下你正在使用的产品照片', score: 10, icon: '/static/mine/icons/task-camera.png', url: '/pages/upload/index' },
  { title: '购物截图（选填）', desc: '上传购物截图，帮助队长确认真实使用', score: 10, icon: '/static/mine/icons/task-receipt.png', url: '/pages/upload/index' }
]
onShow(load)

const joinedTeams = computed(() => teams.value.filter(team => Number(team.joined) === 1 || Boolean(team.role)))
const claim = computed(() => claims.value[0])
const totalContribution = computed(() => joinedTeams.value.reduce((sum, team) => sum + Number(team.contribution || 0), 0))
const stats = computed(() => [
  { label: '已加入小队', value: joinedTeams.value.length, icon: '/static/mine/icons/joined-teams.png' },
  { label: '本月总贡献', value: totalContribution.value, icon: '/static/mine/icons/star.png' },
  { label: '获得证书', value: certificates.value.length, icon: '/static/mine/icons/shield-star.png' },
  { label: '纪念品记录', value: claims.value.length, icon: '/static/mine/icons/gift.png' }
])
const certCards = computed(() => certificates.value.map((cert, index) => ({
  title: cert.title,
  team: cert.teamName || '看中小队',
  date: cert.issuedAt ? `${formatDate(cert.issuedAt)} 获得` : `${Number(cert.progress || 0)}/${Number(cert.requiredCount || 0)} 进度`,
  kind: cert.status === 'unlocked' || cert.status === 'approved' ? (index % 2 === 0 ? 'gold' : 'purple') : 'locked'
})))
function pointerX(event: any) {
  return event?.touches?.[0]?.clientX ?? event?.changedTouches?.[0]?.clientX ?? event?.clientX ?? 0
}

function startCertDrag(event: any) {
  certDrag.value = { active: true, startX: pointerX(event), startLeft: certScrollLeft.value }
}

function moveCertDrag(event: any) {
  if (!certDrag.value.active) return
  const delta = certDrag.value.startX - pointerX(event)
  certScrollLeft.value = Math.max(0, Math.min(180, certDrag.value.startLeft + delta))
}

function endCertDrag() {
  certDrag.value.active = false
}

async function load() {
  hasToken.value = Boolean(getToken())
  if (!hasToken.value) {
    user.value = defaultUser
    teams.value = []
    certificates.value = []
    claims.value = []
    unreadCount.value = 0
    return
  }

  try {
    const [data, unread] = await Promise.all([getMineSummary(), getUnreadMessageCount()])
    user.value = data.user
    teams.value = data.teams || []
    certificates.value = data.certificates || []
    claims.value = data.claims || []
    unreadCount.value = Number(unread.unreadCount || 0)
  } catch {
    toast('我的数据加载失败')
  }
}

function claimStatusText(status?: string) {
  if (status === 'submitted') return '已提交'
  if (status === 'approved') return '已通过'
  if (status === 'shipped') return '已发放'
  if (status === 'rejected') return '未通过'
  return status || '处理中'
}

function formatDate(value: string) {
  const date = new Date(value)
  if (Number.isNaN(date.getTime())) return value
  const pad = (num: number) => String(num).padStart(2, '0')
  return `${date.getFullYear()}.${pad(date.getMonth() + 1)}.${pad(date.getDate())}`
}

function goLoginOrProfile() {
  uni.navigateTo({ url: hasToken.value ? '/pages/profile/index' : '/pages/login/index' })
}

function setAuthMode(mode: 'login' | 'register') {
  authMode.value = mode
}

function onAuthAgreementChange(event: UniHelper.CheckboxGroupOnChangeEvent) {
  authAgreementAccepted.value = event.detail.value.includes('agree')
}

function openAgreement(type: 'user' | 'privacy') {
  uni.navigateTo({ url: `/pages/agreement/index?type=${type}` })
}

async function submitAuth() {
  if (!authAgreementAccepted.value) {
    toast('请先同意用户协议和隐私政策')
    return
  }
  const username = authForm.value.phone.trim()
  if (username.length < 2 || username.length > 32) {
    toast('请输入 2-32 位用户名')
    return
  }
  if (authForm.value.password.length < 6) {
    toast('密码至少 6 位')
    return
  }
  if (authMode.value === 'register' && !authForm.value.inviteCode.trim()) {
    toast('请输入邀请码')
    return
  }

  authLoading.value = true
  try {
    const session = authMode.value === 'login'
      ? await login({
        phone: username,
        password: authForm.value.password
      })
      : await register({
        phone: username,
        password: authForm.value.password,
        nickname: authForm.value.nickname,
        inviteCode: authForm.value.inviteCode
      })
    setSession(session.token, session.user)
    hasToken.value = true
    toast(authMode.value === 'login' ? '登录成功' : '注册成功')
    await load()
  } catch (error) {
    toast(error instanceof ApiError && error.message
      ? error.message
      : (authMode.value === 'login' ? '登录失败，请检查信息' : '注册失败，请检查信息'))
  } finally {
    authLoading.value = false
  }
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
.mine-page {
  min-height: 100vh;
  padding: 28rpx 24rpx calc(160rpx + env(safe-area-inset-bottom));
  background:
    radial-gradient(circle at 24% 86rpx, #fff 0, #fff8f1 230rpx, transparent 270rpx),
    linear-gradient(180deg, #fff8f2, #fffdfb 50%, #fff7f1);
  color: #311a12;
}

.mine-top {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 16rpx;
}

.page-title {
  display: block;
  font-size: 56rpx;
  line-height: 1.05;
  font-weight: 950;
}

.subtitle {
  margin-top: 18rpx;
  display: flex;
  align-items: center;
  gap: 12rpx;
  color: #6f625b;
  font-size: 28rpx;
}

.subtitle i {
  width: 64rpx;
  height: 5rpx;
  border-radius: 999rpx;
  background: #ef5b55;
}

.subtitle image {
  width: 34rpx;
  height: 34rpx;
}

.bell {
  position: relative;
  width: 76rpx;
  height: 76rpx;
  padding: 0;
  border-radius: 50%;
  background: rgba(255, 255, 255, .78);
  border: 1rpx solid #f1dfd7;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: visible;
}

.bell image {
  width: 42rpx;
  height: 42rpx;
}

.bell text {
  position: absolute;
  right: 0;
  top: 0;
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

.bell::after {
  border: 0;
}

.auth-banner {
  position: relative;
  height: 260rpx;
  border-radius: 26rpx;
  overflow: hidden;
  border: 1rpx solid #f1d9cf;
  box-shadow: 0 18rpx 42rpx rgba(98, 48, 28, .1);
}

.auth-banner-bg {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
}

.auth-banner-copy {
  position: absolute;
  left: 38rpx;
  right: 34rpx;
  top: 40rpx;
  z-index: 1;
  display: flex;
  flex-direction: column;
}

.auth-banner-kicker {
  color: #ef4f52;
  font-size: 23rpx;
  font-weight: 900;
}

.auth-banner-title {
  margin-top: 12rpx;
  color: #3d1a0f;
  font-size: 52rpx;
  line-height: 1.06;
  font-weight: 950;
}

.auth-banner-sub {
  margin-top: 10rpx;
  color: #75675f;
  font-size: 28rpx;
}

.auth-card {
  margin-top: 28rpx;
  padding: 28rpx 28rpx 30rpx;
  border: 1rpx solid #f1d9cf;
  border-radius: 22rpx;
  background:
    radial-gradient(circle at 50% -32rpx, rgba(255, 220, 205, .82), transparent 210rpx),
    rgba(255, 255, 255, .94);
  box-shadow: 0 20rpx 50rpx rgba(98, 48, 28, .09);
  display: flex;
  flex-direction: column;
  align-items: center;
}

.auth-tabs {
  width: 100%;
  height: 74rpx;
  padding: 6rpx;
  border-radius: 999rpx;
  background: #fff4ef;
  border: 1rpx solid #f2d8ce;
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 6rpx;
}

.auth-tabs button,
.auth-tabs uni-button {
  min-width: 0;
  height: 60rpx;
  padding: 0;
  border-radius: 999rpx;
  color: #8a6b5d;
  font-size: 27rpx;
  font-weight: 900;
  line-height: 60rpx;
}

.auth-tabs button.active,
.auth-tabs uni-button.active {
  background: #fff;
  color: #ef4f52;
  box-shadow: 0 8rpx 20rpx rgba(98, 48, 28, .08);
}

.auth-form {
  width: 100%;
  margin-top: 24rpx;
  display: flex;
  flex-direction: column;
  gap: 18rpx;
}

.auth-input-row {
  height: 86rpx;
  padding: 0 24rpx;
  border-radius: 18rpx;
  border: 1rpx solid #efdcd2;
  background: #fff;
  display: grid;
  grid-template-columns: 118rpx minmax(0, 1fr);
  align-items: center;
  gap: 12rpx;
}

.auth-input-row text {
  color: #3d281f;
  font-size: 26rpx;
  font-weight: 900;
}

.auth-input-row input {
  min-width: 0;
  height: 82rpx;
  color: #2f1d16;
  font-size: 27rpx;
}

.auth-agreement {
  width: 100%;
  margin-top: 22rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-wrap: nowrap;
  gap: 4rpx;
  color: #8b7a72;
  font-size: 21rpx;
  line-height: 1;
  white-space: nowrap;
  overflow: hidden;
}

.auth-toggle {
  display: inline-flex;
  align-items: center;
  min-width: 0;
  min-height: 34rpx;
}

.auth-label {
  display: inline-flex;
  align-items: center;
  gap: 4rpx;
  white-space: nowrap;
}

.auth-checkbox {
  transform: scale(.72);
  transform-origin: center;
  margin-right: -6rpx;
  flex: 0 0 auto;
}

.auth-check {
  width: 28rpx;
  height: 28rpx;
  margin-top: 2rpx;
  border-radius: 50%;
  border: 2rpx solid #e2c7ba;
  background: #fff;
  color: #fff;
  font-size: 20rpx;
  line-height: 28rpx;
  text-align: center;
  flex: 0 0 auto;
}

.auth-check.checked {
  border-color: #ef4f52;
  background: #ef4f52;
}

.auth-link {
  margin: 0;
  padding: 0 1rpx;
  border: 0;
  background: transparent;
  color: #ef4f52;
  font-size: 21rpx;
  font-weight: 850;
  line-height: 1;
  white-space: nowrap;
  flex: 0 0 auto;
}

.auth-link::after {
  border: 0;
}

.auth-submit {
  width: 100%;
  height: 84rpx;
  margin-top: 24rpx;
  padding: 0;
  border-radius: 999rpx;
  background: linear-gradient(135deg, #ff6b64, #ef4f52);
  color: #fff;
  font-size: 29rpx;
  font-weight: 950;
  line-height: 84rpx;
  box-shadow: 0 14rpx 28rpx rgba(239, 79, 82, .2);
}

.auth-submit[disabled] {
  opacity: .72;
}

.mine-page button,
.mine-page uni-button {
  margin: 0;
  box-sizing: border-box;
  line-height: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  outline: none;
}

.mine-page button::after,
.mine-page uni-button::after {
  border: 0;
}

.profile-card,
.souvenir-card,
.cert-card,
.empty-card,
.tasks-card,
.bottom-tools {
  border: 1rpx solid #f0ded6;
  border-radius: 20rpx;
  background: rgba(255, 255, 255, .9);
  box-shadow: 0 14rpx 38rpx rgba(98, 48, 28, .08);
  overflow: hidden;
}

.empty-card {
  min-height: 148rpx;
  padding: 26rpx;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 18rpx;
  color: #75675f;
  font-size: 27rpx;
}

.empty-card .ghost-btn {
  min-width: 168rpx;
  height: 62rpx;
  padding: 0 22rpx;
  font-size: 25rpx;
}

.profile-card {
  margin-top: 42rpx;
}

.profile-head {
  padding: 32rpx 24rpx;
  display: grid;
  grid-template-columns: 116rpx minmax(0, 1fr);
  gap: 22rpx;
  align-items: start;
}

.avatar-entry {
  position: relative;
  width: 112rpx;
  height: 112rpx;
  border-radius: 50%;
  box-shadow: 0 8rpx 22rpx rgba(87, 43, 25, .12);
}

.avatar-entry:active {
  opacity: .82;
}

.avatar-entry::after {
  content: '';
  position: absolute;
  right: 0;
  bottom: 0;
  width: 28rpx;
  height: 28rpx;
  border-radius: 50%;
  border: 4rpx solid #fff;
  background: #ef4f52;
}

.avatar {
  width: 112rpx;
  height: 112rpx;
  border-radius: 50%;
  display: block;
}

.name-row {
  display: flex;
  align-items: flex-start;
  flex-wrap: wrap;
  gap: 12rpx;
  min-width: 0;
}

.name {
  min-width: 0;
  max-width: 100%;
  white-space: normal;
  word-break: break-all;
  font-size: 40rpx;
  line-height: 1.16;
  font-weight: 950;
}

.verify {
  flex: 0 0 auto;
  padding: 5rpx 12rpx;
  border-radius: 8rpx;
  border: 1rpx solid #e5c488;
  background: #fff5dc;
  color: #9b6a25;
  font-size: 23rpx;
}

.bio {
  display: block;
  margin-top: 14rpx;
  color: #665851;
  font-size: 27rpx;
}

.stat-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  border-top: 1rpx solid #f0ded6;
}

.stat {
  min-height: 150rpx;
  padding: 20rpx 6rpx;
  text-align: center;
  border-right: 1rpx solid #f0ded6;
}

.stat:last-child {
  border-right: 0;
}

.stat image {
  width: 50rpx;
  height: 50rpx;
}

.stat text {
  display: block;
  margin-top: 8rpx;
  color: #6f625b;
  font-size: 23rpx;
}

.stat b {
  display: block;
  margin-top: 8rpx;
  color: #241510;
  font-size: 38rpx;
}

.section-head {
  margin: 34rpx 4rpx 16rpx;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 18rpx;
}

.section-head text {
  font-size: 36rpx;
  font-weight: 950;
}

.section-head button,
.section-head uni-button {
  flex: 0 0 auto;
  min-width: 128rpx;
  height: 42rpx;
  padding: 0;
  background: transparent;
  color: #8f6d5c;
  font-size: 24rpx;
  white-space: nowrap;
}

.souvenir-card {
  position: relative;
  min-height: 310rpx;
  margin-top: 24rpx;
  padding: 76rpx 22rpx 24rpx;
  display: grid;
  grid-template-columns: 190rpx minmax(0, 1fr) 150rpx;
  gap: 18rpx;
  background: linear-gradient(105deg, #fff8e9, #fff0e5);
}

.souvenir-kicker {
  position: absolute;
  left: 24rpx;
  top: 24rpx;
  color: #8b3a22;
  font-size: 31rpx;
  font-weight: 950;
}

.confetti {
  position: absolute;
  right: 0;
  top: -8rpx;
  width: 72rpx;
  height: 72rpx;
}

.souvenir-photo {
  width: 190rpx;
  height: 166rpx;
  border-radius: 16rpx;
}

.souvenir-title {
  display: block;
  font-size: 36rpx;
  line-height: 1.2;
  font-weight: 950;
}

.limit {
  display: inline-flex;
  margin-top: 8rpx;
  border: 1rpx solid #dea467;
  border-radius: 8rpx;
  color: #a26324;
  padding: 4rpx 8rpx;
  font-size: 22rpx;
}

.check {
  margin-top: 10rpx;
  display: flex;
  gap: 8rpx;
  align-items: center;
  color: #5e6b55;
  font-size: 23rpx;
}

.check image {
  width: 24rpx;
  height: 24rpx;
}

.done {
  display: block;
  margin-top: 8rpx;
  color: #75675f;
  font-size: 23rpx;
}

.claim {
  align-self: center;
  display: flex;
  flex-direction: column;
  align-items: center;
  min-width: 0;
}

.claim button,
.claim uni-button {
  width: 142rpx;
  height: 74rpx;
  padding: 0;
  border-radius: 999rpx;
  background: #ff514c;
  color: #fff;
  font-size: 24rpx;
  font-weight: 950;
  white-space: nowrap;
  box-shadow: 0 10rpx 22rpx rgba(239, 79, 82, .18);
}

.claim text {
  display: block;
  margin-top: 14rpx;
  color: #75675f;
  font-size: 22rpx;
}

.cert-card {
  padding: 18rpx 0 16rpx;
}

.cert-scroll {
  width: 100%;
  height: 174rpx;
  white-space: nowrap;
  scrollbar-width: none;
  -ms-overflow-style: none;
  cursor: grab;
  user-select: none;
  touch-action: pan-x;
}

.cert-track {
  display: inline-flex;
  gap: 16rpx;
  padding: 0 18rpx;
  min-width: 838rpx;
  box-sizing: border-box;
}

.cert-scroll::-webkit-scrollbar,
.cert-scroll ::-webkit-scrollbar {
  width: 0;
  height: 0;
  display: none;
}

.cert {
  position: relative;
  flex: 0 0 250rpx;
  width: 250rpx;
  height: 154rpx;
  padding: 28rpx 14rpx 16rpx;
  border-radius: 10rpx;
  border: 1rpx solid #efd4b2;
  display: inline-flex;
  flex-direction: column;
  align-items: center;
  background: linear-gradient(135deg, #fffaf3, #fff3df);
  color: #954b27;
}

.cert.purple {
  background: linear-gradient(135deg, #fbf8ff, #f1eaff);
  border-color: #dacdf4;
  color: #724196;
}

.cert.locked {
  background: linear-gradient(135deg, #f7f7f5, #ecefee);
  border-color: #d8dcda;
  color: #73787d;
}

.cert-title {
  max-width: 100%;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  font-size: 27rpx;
  font-weight: 950;
}

.cert-team,
.cert-date {
  max-width: 100%;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  margin-top: 12rpx;
  color: inherit;
  font-size: 21rpx;
  opacity: .78;
}

.cert-lock {
  position: absolute;
  right: 16rpx;
  top: 18rpx;
  width: 28rpx;
  height: 28rpx;
}

.dots {
  display: flex;
  justify-content: center;
  gap: 12rpx;
  margin-top: 16rpx;
}

.dots i {
  width: 10rpx;
  height: 10rpx;
  border-radius: 50%;
  background: #d6cfca;
}

.dots .on {
  background: #ef5b55;
}

.tasks-card {
  padding: 0 22rpx;
}

.task {
  min-height: 104rpx;
  display: grid;
  grid-template-columns: 56rpx minmax(0, 1fr) 112rpx;
  gap: 14rpx;
  align-items: center;
  border-bottom: 1rpx solid #f0ded6;
}

.task:last-child {
  border-bottom: 0;
}

.task image {
  width: 50rpx;
  height: 50rpx;
}

.task-title {
  display: block;
  max-width: 100%;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  color: #241510;
  font-size: 28rpx;
  font-weight: 900;
}

.task-desc {
  display: block;
  margin-top: 6rpx;
  max-width: 100%;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  color: #75675f;
  font-size: 23rpx;
}

.score {
  display: none;
  color: #f08318;
  font-size: 23rpx;
}

.task button,
.task uni-button {
  width: 104rpx;
  height: 58rpx;
  padding: 0;
  border-radius: 999rpx;
  background: #fff0ef;
  color: #ef4f52;
  font-size: 24rpx;
  font-weight: 850;
  white-space: nowrap;
}

.bottom-tools {
  margin-top: 28rpx;
  padding: 12rpx;
  background: rgba(255, 255, 255, .68);
  box-shadow: none;
}

.bottom-tool-card {
  width: 100%;
  min-height: 104rpx;
  padding: 0 20rpx;
  border-radius: 18rpx;
  border: 1rpx solid #f2ded5;
  background: linear-gradient(135deg, #fffaf7 0%, #fff3ee 100%);
  color: #2c1711;
  display: grid;
  grid-template-columns: 54rpx minmax(0, 1fr) 32rpx;
  gap: 16rpx;
  align-items: center;
  box-sizing: border-box;
}

.bottom-tool-card:active {
  opacity: .88;
}

.bottom-tool-icon {
  width: 54rpx;
  height: 54rpx;
  border-radius: 18rpx;
  background: #ff6266;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 8rpx 18rpx rgba(239, 79, 82, .16);
}

.bottom-tool-icon image {
  width: 32rpx;
  height: 32rpx;
  filter: brightness(0) invert(1);
}

.bottom-tool-copy {
  min-width: 0;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 8rpx;
}

.bottom-tool-copy text {
  max-width: 100%;
  color: #352019;
  font-size: 28rpx;
  font-weight: 950;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.bottom-tool-copy b {
  max-width: 100%;
  color: #8d766d;
  font-size: 22rpx;
  font-weight: 750;
  line-height: 1.25;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.bottom-tool-arrow {
  color: #d76863;
  font-size: 30rpx;
  font-weight: 950;
  line-height: 1;
  text-align: right;
}

</style>
