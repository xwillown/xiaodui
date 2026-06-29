<template>
  <view class="team-page">
    <view class="top-nav">
      <button class="home-btn" @tap="go('/pages/home/index')">
        <image src="/static/legacy/team-assets/icons/home.svg" mode="aspectFit" />
      </button>
      <view class="team-switch" data-testid="team-switch-pill" @click.stop="openTeamSwitcher()">
        <text>{{ activeTeam?.name || '小凤小队' }}</text>
        <view class="down" />
      </view>
      <view class="switch-link" data-testid="team-switch-link" @click.stop="openTeamSwitcher()">
        <image src="/static/legacy/team-assets/icons/swap.svg" mode="aspectFit" />
        <text>切换小队</text>
      </view>
      <button class="icon-btn" @tap="go('/pages/messages/index')">
        <image src="/static/legacy/team-assets/icons/bell.svg" mode="aspectFit" />
      </button>
      <button v-if="canManageActiveTeam" class="icon-btn" @tap="go('/pages/captain/index')">
        <image src="/static/legacy/team-assets/icons/share.svg" mode="aspectFit" />
      </button>
    </view>

      <view class="joined-card">
      <view class="joined-head">
        <text>已加入 <b>{{ joinedTeams.length }}</b> 个小队</text>
        <button @tap="toggleJoinedList()">{{ tab === 'joined' ? '收起管理' : '管理我的小队 〉' }}</button>
      </view>
      <view class="joined-row">
        <view v-for="(team, index) in orderedJoinedTeams.slice(0, 3)" :key="team.id" class="mini-team" @tap="selectTeam(team)">
          <image :src="teamAvatar(team, index)" mode="aspectFill" />
          <text>{{ shortName(team.name) }}</text>
          <text v-if="activeTeam?.id === team.id" class="check">✓</text>
        </view>
        <button class="switch-btn" @tap="openTeamSwitcher()">切换</button>
      </view>
      <view v-if="tab === 'joined'" class="manage-list">
        <view v-for="(team, index) in orderedJoinedTeams" :key="team.id" class="manage-row" :class="{ active: activeTeam?.id === team.id }">
          <image :src="teamAvatar(team, index)" mode="aspectFill" />
          <view class="manage-copy" @tap="selectTeam(team)">
            <text>{{ team.name }}</text>
            <text>{{ team.role === 'leader' ? '队长小队' : `贡献 ${Number(team.contribution || 0)}` }}</text>
          </view>
          <button v-if="team.role === 'leader'" class="small-btn muted" @tap="go('/pages/captain/index?tab=settings')">管理</button>
          <button v-else class="small-btn danger" @tap="leave(team)">退出</button>
        </view>
        <view v-if="!joinedTeams.length" class="empty-panel">
          <text>你还没有加入小队</text>
          <button @tap="go('/pages/home/index')">去选择小队</button>
        </view>
      </view>
    </view>

    <view v-if="activeTeam" class="team-hero">
      <image class="leader" :src="teamHeroAvatar(activeTeam)" mode="aspectFill" />
      <view class="hero-main">
        <view class="hero-title-row">
          <text class="hero-title">{{ activeTeam.name }}</text>
          <text class="captain-tag">♛ 队长</text>
        </view>
        <text class="hero-sub">{{ activeTeam.slogan || '一起推荐好物，认真反馈拿认可' }}</text>
      </view>
      <button v-if="canManageActiveTeam" class="settings" @tap="go('/pages/captain/index?tab=settings')">
        <image src="/static/legacy/team-assets/icons/settings.svg" mode="aspectFit" />
        <text>小队设置 〉</text>
      </button>
      <view class="hero-stats">
        <view class="hero-stat">
          <image src="/static/legacy/team-assets/icons/stat-bonus.svg" mode="aspectFit" />
          <text>本月总奖金</text>
          <b class="red">¥{{ Number(activeTeam.bonusPool || 0).toFixed(0) }}</b>
        </view>
        <view class="hero-stat">
          <image src="/static/legacy/team-assets/icons/stat-bag.svg" mode="aspectFit" />
          <text>对外展示产品</text>
          <b>{{ Number(activeTeam.activeProducts || 0) }}/{{ teamMonthlyProductLimit }}</b>
        </view>
        <view class="hero-stat">
          <image src="/static/legacy/team-assets/icons/stat-members.svg" mode="aspectFit" />
          <text>队员</text>
          <b>{{ Number(activeTeam.memberCount || 0) }}</b>
        </view>
        <view class="hero-stat">
          <image src="/static/legacy/team-assets/icons/stat-crown.svg" mode="aspectFit" />
          <text>我的排名</text>
          <b>{{ activeTeam.ranking || '-' }}</b>
        </view>
      </view>
      <view class="hero-foot">
        <text>10个产品榜 + 1个小队总榜 ⓘ</text>
        <button @tap="go('/pages/rules/index')">规则说明 〉</button>
      </view>
    </view>

    <view class="action-row">
      <button class="action-card" @tap="go(`/pages/recommend/index?teamId=${activeTeam?.id || ''}`)">
        <view class="action-icon red"><image src="/static/legacy/team-assets/icons/plus.svg" mode="aspectFit" /></view>
        <view class="action-copy"><text class="action-title">推荐产品</text><text class="action-sub">分享正在用的好物</text></view>
      </button>
      <button class="action-card" @tap="goTeamFeedback()">
        <view class="action-icon orange"><image src="/static/legacy/team-assets/icons/pencil.svg" mode="aspectFit" /></view>
        <view class="action-copy"><text class="action-title">写真反馈</text><text class="action-sub">真实体验很重要</text></view>
      </button>
      <button class="action-card" @tap="go(`/pages/team-leaderboard/index?teamId=${activeTeam?.id || 1}`)">
        <view class="action-icon purple"><image src="/static/legacy/team-assets/icons/chart.svg" mode="aspectFit" /></view>
        <view class="action-copy"><text class="action-title">看总榜</text><text class="action-sub">看看大家的贡献</text></view>
      </button>
    </view>

    <view class="souvenir" @tap="go('/pages/souvenir/index')">
      <view class="souvenir-copy">
        <text class="gift">🎁 本月小队纪念品</text>
        <text class="souvenir-title">{{ currentSouvenir?.name || '小队纪念品' }} <b>限量{{ currentSouvenir?.quotaTotal || 0 }}份</b></text>
        <text class="souvenir-sub">{{ currentSouvenir?.description || '完成真实条件后可申请领取' }}</text>
        <button>查看领取条件 〉</button>
      </view>
      <image :src="normalizeImageUrl(currentSouvenir?.imageUrl, '/static/legacy/team-assets/images/souvenir-cup.png')" mode="aspectFit" />
    </view>

    <view class="products">
        <view class="list-head">
        <text>对外展示产品 <b>({{ teamProducts.length }}/{{ teamMonthlyProductLimit }})</b></text>
        <button @tap="go('/pages/product/index')">全部产品 〉</button>
      </view>
      <view v-for="(product, index) in teamProducts" :key="product.id" class="product-row">
        <image :src="productImage(product, index)" mode="aspectFill" />
        <view class="product-copy">
          <text class="product-name">{{ product.name }}</text>
          <text class="product-pool">产品榜奖金池 <b>¥{{ Number(product.bonusPool || 0).toFixed(0) }}</b></text>
          <text class="participants">{{ Number(product.participants || 0) }}人参与</text>
        </view>
        <view class="product-actions">
          <text class="status" :class="product.status">{{ statusText(product.status) }}</text>
          <button class="join-product" @tap="joinProductFeedback(product)">参与</button>
          <button class="rank-btn" @tap="go(`/pages/product-leaderboard/index?productId=${product.id}`)">看榜</button>
        </view>
      </view>
      <view v-if="!teamProducts.length" class="empty-products">
        <text>当前小队暂无对外展示产品</text>
        <button @tap="go(`/pages/recommend/index?teamId=${activeTeam?.id || ''}`)">推荐产品</button>
      </view>
    </view>

    <view class="cert-progress">
      <image src="/static/legacy/team-assets/images/cert-medal.png" mode="aspectFit" />
      <view class="cert-copy">
        <text>真实体验官证书 ⓘ</text>
        <text>完成真实反馈和实拍上传后解锁证书</text>
      </view>
      <button @tap="goTeamFeedback()">去完成</button>
    </view>

  </view>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { onLoad, onShow } from '@dcloudio/uni-app'
import { getProducts, getSouvenirCurrent, getTeams, joinProduct, joinTeam, leaveTeam, type Product, type SouvenirClaim, type Team } from '../../api/dui'
import { ApiError } from '../../api/request'
import { normalizeImageUrl, requireLogin, toast } from '../../utils/nativeData'

const teams = ref<Team[]>([])
const products = ref<Product[]>([])
const currentSouvenir = ref<SouvenirClaim | null>(null)
const activeTeam = ref<Team | null>(null)
const tab = ref<'summary' | 'joined'>('summary')
const MONTHLY_PRODUCT_LIMIT_DEFAULT = 10

onLoad((query) => {
  if (query?.tab === 'switch') tab.value = 'joined'
  if (query?.tab === 'joined' || query?.tab === 'mine') tab.value = 'joined'
})
onShow(load)

const joinedTeams = computed(() => teams.value.filter(team => Number(team.joined) === 1 || Boolean(team.role)))
const orderedJoinedTeams = computed(() => {
  const currentId = Number(activeTeam.value?.id || 0)
  if (!currentId) return joinedTeams.value
  const current = joinedTeams.value.find(team => Number(team.id) === currentId)
  if (!current) return joinedTeams.value
  return [current, ...joinedTeams.value.filter(team => Number(team.id) !== currentId)]
})
const canManageActiveTeam = computed(() => activeTeam.value?.role === 'leader')
const teamProducts = computed(() => {
  if (!activeTeam.value) return products.value
  return products.value
    .filter(product => Number(product.currentTeamId || 0) === Number(activeTeam.value?.id || 0))
    .filter((product) => isTeamActiveProduct(product))
    .slice(0, teamMonthlyProductLimit.value)
})
const teamMonthlyProductLimit = computed(() => {
  const raw = Number(activeTeam.value?.monthlyProductLimit || MONTHLY_PRODUCT_LIMIT_DEFAULT)
  if (!Number.isFinite(raw)) return MONTHLY_PRODUCT_LIMIT_DEFAULT
  return Math.min(10, Math.max(1, Math.trunc(raw)))
})

async function load() {
  try {
    applyPendingTab()
    const [teamRows, productRows] = await Promise.all([getTeams(), getProducts()])
    teams.value = teamRows
    products.value = productRows
    const currentId = activeTeam.value?.id || 0
    activeTeam.value = teamRows.find(team => team.id === currentId) || joinedTeams.value[0] || teamRows[0] || null
    currentSouvenir.value = await getSouvenirCurrent(activeTeam.value?.id)
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin('/pages/team/index')
    else toast('小队加载失败')
  }
}

function applyPendingTab() {
  const pending = uni.getStorageSync('kanzhongPendingTeamTab')
  if (pending === 'switch' || pending === 'joined') {
    tab.value = 'joined'
    uni.removeStorageSync('kanzhongPendingTeamTab')
  }
}

function teamAvatar(team: Team, index: number) {
  const fallback = ['/static/legacy/team-assets/images/avatar-xiaofeng.png', '/static/legacy/team-assets/images/avatar-najie.png', '/static/legacy/team-assets/images/avatar-hongjie.png'][index % 3]
  return normalizeImageUrl(team.avatarUrl, fallback)
}

function teamHeroAvatar(team?: Team | null) {
  return normalizeImageUrl(team?.avatarUrl, '/static/legacy/team-assets/images/leader-xiaofeng-large.png')
}

function productImage(product: Product, index: number) {
  const fallback = ['/static/legacy/team-assets/images/product-shampoo.png', '/static/legacy/team-assets/images/product-kettle.png', '/static/legacy/team-assets/images/product-cream.png'][index % 3]
  return normalizeImageUrl(product.imageUrl, fallback)
}

function shortName(name: string) {
  return name.replace('小队', '')
}

function statusText(status?: string) {
  if (status === 'price_voting') return '价格投票中'
  if (status === 'live_preview') return '直播预告'
  return '征集中'
}

function isTeamActiveProduct(product: Product) {
  if (product.status !== 'active') return false
  if (product.isFeatured !== undefined && Number(product.isFeatured) === 0) return false
  return true
}

function isJoined(team: Team) {
  return Number(team.joined) === 1 || Boolean(team.role)
}

function selectTeam(team: Team) {
  activeTeam.value = team
  tab.value = 'joined'
}

function openTeamSwitcher() {
  toggleJoinedList()
}

function toggleJoinedList() {
  tab.value = tab.value === 'joined' ? 'summary' : 'joined'
}

async function join(team: Team) {
  try {
    await joinTeam(team.id)
    const joinedTeam = markTeamMembership(team.id, true)
    toast('已加入小队')
    activeTeam.value = joinedTeam || team
    tab.value = 'joined'
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin('/pages/team/index')
    else toast(error instanceof ApiError && error.message ? error.message : '加入失败')
  }
}

function markTeamMembership(teamId: number, joined: boolean) {
  let updatedTeam: Team | null = null
  teams.value = teams.value.map((item) => {
    if (Number(item.id) !== Number(teamId)) return item
    const alreadyJoined = isJoined(item)
    updatedTeam = {
      ...item,
      joined: joined ? 1 : 0,
      role: joined ? item.role || 'member' : '',
      memberCount: Math.max(0, Number(item.memberCount || 0) + (joined && !alreadyJoined ? 1 : !joined && alreadyJoined ? -1 : 0))
    }
    return updatedTeam
  })
  return updatedTeam
}

async function joinProductFeedback(product: Product) {
  const url = `/pages/feedback/index?productId=${product.id}`
  try {
    await joinProduct(product.id, 'join')
    go(url)
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin(url)
    else toast(error instanceof ApiError && error.message ? error.message : '操作失败')
  }
}

function goTeamFeedback() {
  const product = teamProducts.value[0]
  if (product) {
    joinProductFeedback(product)
    return
  }
  go('/pages/feedback/index')
}

function leave(team: Team) {
  uni.showModal({
    title: '退出小队',
    content: `确定退出${team.name}吗？退出后将不再显示该小队身份。`,
    confirmText: '退出',
    confirmColor: '#ef4f52',
    success: async (res) => {
      if (!res.confirm) return
      try {
        await leaveTeam(team.id)
        const nextTeam = markTeamMembership(team.id, false)
        toast('已退出小队')
        if (activeTeam.value?.id === team.id) activeTeam.value = nextTeam
      } catch (error) {
        if (error instanceof ApiError && error.statusCode === 401) requireLogin('/pages/team/index')
        else toast(error instanceof ApiError && error.message ? error.message : '退出失败')
      }
    }
  })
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
.team-page {
  min-height: 100vh;
  width: 100%;
  overflow-x: hidden;
  padding: 36rpx 26rpx calc(160rpx + env(safe-area-inset-bottom));
  background:
    radial-gradient(circle at 20% 40rpx, rgba(255, 238, 221, .9), transparent 260rpx),
    linear-gradient(180deg, #fff8f3 0%, #fffdfb 56%, #fff7f2 100%);
  color: #2d1710;
}

.top-nav {
  position: relative;
  z-index: 12;
  display: grid;
  grid-template-columns: 54rpx minmax(142rpx, 176rpx) minmax(0, 1fr) 54rpx 54rpx;
  align-items: center;
  gap: 8rpx;
  min-height: 78rpx;
  padding-top: 8rpx;
  overflow: visible;
}

.home-btn,
.icon-btn {
  position: relative;
  height: 58rpx;
  display: flex;
  align-items: center;
  justify-content: center;
}

.home-btn image,
.icon-btn image,
.switch-link image {
  width: 36rpx;
  height: 36rpx;
}

.team-switch {
  min-width: 0;
  width: 164rpx;
  height: 58rpx;
  padding: 0 14rpx;
  border-radius: 999rpx;
  border: 1rpx solid #ffaaa5;
  color: #e83f3c;
  background: #fff6f4;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6rpx;
  font-size: 25rpx;
  font-weight: 900;
  box-sizing: border-box;
  overflow: hidden;
}

.team-switch text:first-child {
  min-width: 0;
  flex: 1;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.team-switch .down {
  flex: 0 0 auto;
  width: 13rpx;
  height: 13rpx;
  border-right: 3rpx solid currentColor;
  border-bottom: 3rpx solid currentColor;
  transform: translateY(-2rpx) rotate(45deg);
  box-sizing: border-box;
}

.switch-link {
  min-width: 0;
  display: flex;
  align-items: center;
  gap: 10rpx;
  color: #3e2f29;
  font-size: 25rpx;
}

.switch-link text {
  min-width: 0;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.badge {
  position: absolute;
  right: 4rpx;
  top: 2rpx;
  min-width: 28rpx;
  height: 28rpx;
  padding: 0 5rpx;
  border-radius: 999rpx;
  background: #ff5857;
  border: 3rpx solid #fff;
  box-sizing: border-box;
  color: #fff;
  font-size: 17rpx;
  font-weight: 900;
  display: flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
  box-shadow: 0 4rpx 10rpx rgba(255, 88, 87, .28);
  transform: translate(30%, -28%);
}

.joined-card,
.team-hero,
.products,
.cert-progress {
  border: 1rpx solid #f0ded6;
  border-radius: 18rpx;
  background: rgba(255, 255, 255, .92);
  box-shadow: 0 12rpx 34rpx rgba(110, 52, 27, .07);
}

.joined-card {
  margin-top: 22rpx;
  padding: 20rpx 28rpx 26rpx;
}

.joined-head {
  display: flex;
  justify-content: space-between;
  color: #5b4a43;
  font-size: 27rpx;
}

.joined-head b {
  font-size: 38rpx;
  color: #231610;
}

.joined-head button {
  color: #8a7d76;
  font-size: 25rpx;
}

.joined-row {
  margin-top: 18rpx;
  display: flex;
  align-items: center;
  gap: 28rpx;
}

.mini-team {
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8rpx;
  color: #594943;
  font-size: 24rpx;
}

.mini-team image {
  width: 76rpx;
  height: 76rpx;
  border-radius: 50%;
}

.check {
  position: absolute;
  right: -4rpx;
  top: -4rpx;
  width: 28rpx;
  height: 28rpx;
  border-radius: 50%;
  background: #ff5a58;
  color: #fff;
  font-size: 20rpx;
  display: flex;
  align-items: center;
  justify-content: center;
}

.switch-btn {
  margin-left: auto;
  width: 140rpx;
  height: 70rpx;
  border-radius: 999rpx;
  background: linear-gradient(135deg, #ff6e68, #ff4349);
  color: #fff;
  font-size: 30rpx;
  font-weight: 900;
}

.manage-list {
  margin-top: 18rpx;
  display: grid;
  gap: 12rpx;
}

.manage-row {
  position: relative;
  display: grid;
  grid-template-columns: 72rpx minmax(0, 1fr) 118rpx;
  gap: 14rpx;
  align-items: center;
  padding: 14rpx;
  border: 1rpx solid #f0ded6;
  border-radius: 16rpx;
  background: #fffaf6;
  overflow: hidden;
}

.manage-row.active {
  border-color: #ffaaa5;
  background: #fff3f1;
}

.manage-row.joined {
  border-color: #ff9f9b;
  background: #fff7f5;
}

.manage-row image {
  width: 72rpx;
  height: 72rpx;
  border-radius: 50%;
  background: #f6ede8;
}

.manage-copy {
  min-width: 0;
}

.manage-copy text {
  display: block;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.manage-copy text:first-child {
  color: #2d1710;
  font-size: 28rpx;
  font-weight: 950;
}

.manage-copy text:last-child {
  margin-top: 6rpx;
  color: #756962;
  font-size: 22rpx;
}

.small-btn {
  width: 118rpx;
  height: 56rpx;
  border-radius: 999rpx;
  font-size: 23rpx;
  font-weight: 900;
  line-height: 56rpx;
}

.small-btn::after {
  border: 0;
}

.small-btn.primary {
  background: #ef4f52;
  color: #fff;
}

.small-btn.muted {
  background: #fff0ef;
  color: #ef4f52;
  border: 1rpx solid #ffb8b4;
}

.small-btn.danger {
  background: #fff0ef;
  color: #ef4f52;
}

.empty-panel,
.empty-products {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16rpx;
  padding: 20rpx;
  border-radius: 16rpx;
  background: #fff8f3;
  color: #756962;
  font-size: 25rpx;
}

.empty-panel button,
.empty-products button {
  flex: 0 0 170rpx;
  height: 56rpx;
  border-radius: 999rpx;
  background: #fff0ef;
  color: #ef4f52;
  font-size: 23rpx;
  font-weight: 900;
  line-height: 56rpx;
}

.empty-panel button::after,
.empty-products button::after {
  border: 0;
}

.team-hero {
  position: relative;
  margin-top: 24rpx;
  padding: 28rpx 28rpx 26rpx;
}

.leader {
  width: 150rpx;
  height: 150rpx;
  border-radius: 50%;
  border: 6rpx solid #fff4ef;
}

.hero-main {
  position: absolute;
  left: 210rpx;
  top: 48rpx;
  right: 176rpx;
}

.hero-title-row {
  display: flex;
  align-items: center;
  gap: 12rpx;
}

.hero-title {
  max-width: 220rpx;
  font-size: 42rpx;
  line-height: 1.1;
  font-weight: 950;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.captain-tag {
  padding: 6rpx 12rpx;
  border-radius: 8rpx;
  background: #e69a2e;
  color: #fff;
  font-size: 24rpx;
  font-weight: 850;
}

.hero-sub {
  display: block;
  margin-top: 18rpx;
  max-width: 100%;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  color: #6f625b;
  font-size: 27rpx;
  line-height: 1.25;
}

.settings {
  position: absolute;
  right: 28rpx;
  top: 48rpx;
  width: 150rpx;
  height: 58rpx;
  padding: 0 12rpx;
  border-radius: 999rpx;
  border: 1rpx solid #eadbd2;
  background: #fffaf6;
  display: flex;
  align-items: center;
  gap: 6rpx;
  color: #4f443f;
  font-size: 22rpx;
  box-sizing: border-box;
}

.settings text {
  min-width: 0;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.settings image {
  width: 28rpx;
  height: 28rpx;
}

.hero-stats {
  margin-top: 34rpx;
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  border-top: 1rpx solid #f0ded6;
  padding-top: 24rpx;
}

.hero-stat {
  min-width: 0;
  text-align: center;
  border-right: 1rpx solid #f0ded6;
}

.hero-stat:last-child {
  border-right: 0;
}

.hero-stat image {
  width: 50rpx;
  height: 50rpx;
}

.hero-stat text {
  display: block;
  margin-top: 10rpx;
  color: #6f625b;
  font-size: 25rpx;
}

.hero-stat b {
  display: block;
  margin-top: 12rpx;
  color: #21140f;
  font-size: 42rpx;
}

.hero-stat .red {
  color: #ff514c;
}

.hero-foot {
  margin-top: 24rpx;
  display: flex;
  justify-content: space-between;
  color: #796d66;
  font-size: 24rpx;
}

.hero-foot button {
  color: #8c7d76;
  font-size: 24rpx;
}

.action-row {
  margin-top: 24rpx;
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12rpx;
}

.action-card {
  min-height: 96rpx;
  min-width: 0;
  padding: 14rpx 10rpx;
  border-radius: 16rpx;
  border: 1rpx solid #f0ded6;
  background: #fff;
  display: flex;
  align-items: center;
  gap: 10rpx;
  text-align: left;
}

.action-icon {
  width: 52rpx;
  height: 52rpx;
  border-radius: 14rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  flex: 0 0 auto;
}

.action-icon image {
  width: 30rpx;
  height: 30rpx;
}

.action-icon.red { background: #ff514c; }
.action-icon.orange { background: #ef9618; }
.action-icon.purple { background: #6b61ff; }

.action-copy {
  min-width: 0;
  flex: 1;
}

.action-title {
  display: block;
  color: #241510;
  font-size: 25rpx;
  font-weight: 950;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.action-sub {
  display: block;
  margin-top: 5rpx;
  color: #82756f;
  font-size: 20rpx;
  line-height: 1.2;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.souvenir {
  margin-top: 24rpx;
  min-height: 250rpx;
  padding: 28rpx;
  border-radius: 18rpx;
  overflow: hidden;
  background: #fff0df;
  display: grid;
  grid-template-columns: minmax(0, 1fr) 240rpx;
  gap: 18rpx;
  align-items: center;
}

.souvenir-copy {
  min-width: 0;
}

.gift {
  display: block;
  color: #a75b22;
  font-size: 27rpx;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.souvenir-title {
  display: block;
  margin-top: 18rpx;
  color: #7a2d1f;
  font-size: 36rpx;
  line-height: 1.18;
  font-weight: 950;
}

.souvenir-title b {
  display: inline-flex;
  vertical-align: middle;
  font-size: 24rpx;
  border: 1rpx solid #b98255;
  border-radius: 8rpx;
  padding: 4rpx 8rpx;
  font-weight: 700;
}

.souvenir-sub {
  display: block;
  margin-top: 18rpx;
  color: #8a3e2b;
  font-size: 26rpx;
  line-height: 1.35;
}

.souvenir button {
  margin-top: 24rpx;
  width: 260rpx;
  max-width: 100%;
  height: 58rpx;
  padding: 0;
  border-radius: 999rpx;
  border: 1rpx solid #b98255;
  color: #9c572e;
  font-size: 24rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
  box-sizing: border-box;
  white-space: nowrap;
}

.souvenir button::after {
  border: 0;
}

.souvenir image {
  position: static;
  width: 240rpx;
  height: 188rpx;
  border-radius: 10rpx;
  pointer-events: none;
}

.products {
  margin-top: 24rpx;
  padding: 20rpx 22rpx 12rpx;
}

.list-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 18rpx;
  padding-bottom: 18rpx;
  border-bottom: 1rpx solid #f0ded6;
}

.list-head text {
  font-size: 32rpx;
  font-weight: 950;
}

.list-head b,
.list-head button {
  color: #7a6d67;
  font-size: 25rpx;
  font-weight: 500;
}

.list-head button {
  flex: 0 0 auto;
  height: 44rpx;
  padding: 0;
  background: transparent;
  white-space: nowrap;
  line-height: 1;
}

.list-head button::after {
  border: 0;
}

.product-row {
  display: grid;
  grid-template-columns: 142rpx minmax(0, 1fr) 132rpx;
  gap: 14rpx;
  padding: 22rpx 0;
  border-bottom: 1rpx solid #f2e7e0;
  align-items: center;
}

.product-row:last-child {
  border-bottom: 0;
}

.product-row > image {
  width: 142rpx;
  height: 116rpx;
  border-radius: 12rpx;
}

.product-name {
  display: block;
  max-width: 100%;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  font-size: 30rpx;
  line-height: 1.25;
  font-weight: 950;
}

.product-pool,
.participants {
  display: block;
  margin-top: 12rpx;
  color: #6f625b;
  font-size: 24rpx;
}

.product-pool b {
  color: #ff514c;
  font-size: 28rpx;
}

.product-actions {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8rpx;
  align-content: center;
  justify-items: stretch;
  min-width: 0;
}

.status {
  grid-column: 1 / 3;
  justify-self: end;
  width: 132rpx;
  min-height: 44rpx;
  padding: 0 14rpx;
  box-sizing: border-box;
  border-radius: 10rpx;
  background: #e9f7e4;
  color: #29933b;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 22rpx;
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.status.price_voting { background: #fff0df; color: #d9821f; }
.status.live_preview { background: #fff0ef; color: #ef4f52; }

.join-product,
.rank-btn {
  width: 62rpx;
  height: 56rpx;
  padding: 0;
  border-radius: 12rpx;
  font-size: 24rpx;
  font-weight: 900;
  display: flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
  box-sizing: border-box;
  white-space: nowrap;
}

.join-product::after,
.rank-btn::after {
  border: 0;
}

.join-product {
  background: #ff514c;
  color: #fff;
}

.rank-btn {
  border: 1rpx solid #ded8d4;
  color: #2f211b;
}

.cert-progress {
  margin-top: 24rpx;
  padding: 22rpx;
  display: grid;
  grid-template-columns: 80rpx minmax(0, 1fr) 140rpx;
  gap: 14rpx;
  align-items: center;
  background: #fff7ef;
}

.cert-progress image {
  width: 72rpx;
  height: 72rpx;
}

.cert-copy text:first-child {
  display: block;
  font-size: 30rpx;
  font-weight: 950;
}

.cert-copy text:last-child {
  display: block;
  margin-top: 10rpx;
  color: #6f625b;
  font-size: 24rpx;
}

.cert-copy b {
  color: #ef4f52;
}

.progress text {
  display: block;
  color: #7a2d1f;
  font-size: 42rpx;
  font-weight: 950;
  text-align: center;
}

.progress view {
  height: 10rpx;
  margin-top: 10rpx;
  border-radius: 999rpx;
  background: #ded8d4;
}

.progress i {
  display: block;
  width: 34%;
  height: 100%;
  border-radius: 999rpx;
  background: #ef4f52;
}

.cert-progress button {
  grid-column: 3;
  justify-self: center;
  width: 132rpx;
  height: 60rpx;
  padding: 0;
  border-radius: 999rpx;
  background: #ff514c;
  color: #fff;
  font-size: 26rpx;
  font-weight: 900;
  display: flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
  box-sizing: border-box;
  white-space: nowrap;
}

.cert-progress button::after {
  border: 0;
}
</style>
