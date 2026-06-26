<template>
  <view class="plain-page">
    <KzHeader title="队长后台" subtitle="审核反馈、确认产品推荐、配置小队活动" back />

    <view class="tabs">
      <button :class="{ active: tab === 'feedback' }" @tap="tab = 'feedback'">反馈审核</button>
      <button :class="{ active: tab === 'recommend' }" @tap="tab = 'recommend'">产品审核</button>
      <button :class="{ active: tab === 'settings' }" @tap="tab = 'settings'">小队配置</button>
    </view>

    <view v-if="tab === 'feedback'" class="list">
      <KzCard v-for="item in dashboard.pendingFeedback" :key="item.id" class="review">
        <view class="review-head">
          <text class="title">{{ item.productName || '产品反馈' }}</text>
          <StatusTag :status="item.status" />
        </view>
        <text class="desc">{{ item.nickname || '成员' }}：{{ item.likes || item.dislikes || '等待审核' }}</text>
        <view class="actions">
          <button class="ghost-btn" @tap="handleFeedback(item.id, 'supplement')">要求补充</button>
          <button class="ghost-btn" @tap="handleFeedback(item.id, 'rejected')">驳回</button>
          <button class="primary-btn" @tap="handleFeedback(item.id, 'approved')">通过</button>
        </view>
      </KzCard>
      <KzCard v-if="!dashboard.pendingFeedback.length" class="empty">暂无待审核反馈。</KzCard>
    </view>

    <view v-if="tab === 'recommend'" class="list">
      <KzCard v-for="item in dashboard.pendingRecommendations" :key="item.id" class="review">
        <view class="review-head">
          <text class="title">{{ item.name }}</text>
          <StatusTag :status="item.status" />
        </view>
        <text class="desc">{{ item.category || '未分类' }} · {{ item.reason || '暂无推荐理由' }}</text>
        <view class="actions">
          <button class="ghost-btn" @tap="handleRecommendation(item.id, 'supplement')">要求补充</button>
          <button class="ghost-btn" @tap="handleRecommendation(item.id, 'rejected')">驳回</button>
          <button class="primary-btn" @tap="handleRecommendation(item.id, 'approved')">通过</button>
        </view>
      </KzCard>
      <KzCard v-if="!dashboard.pendingRecommendations.length" class="empty">暂无待审核产品推荐。</KzCard>
    </view>

    <view v-if="tab === 'settings'" class="list">
      <KzCard class="settings">
        <text class="title">图片上传设置</text>
        <view class="field">
          <text>压缩质量（1-100，默认 50）</text>
          <input v-model="uploadQuality" class="field-input" type="number" />
        </view>
        <button class="primary-btn submit" @tap="saveUploadConfig">保存上传设置</button>
      </KzCard>
      <KzCard v-for="team in dashboard.teams" :key="team.id" class="settings">
        <text class="title">{{ team.name }}</text>
        <view class="field">
          <text>小队口号</text>
          <input v-model="settings[team.id].slogan" class="field-input" />
        </view>
        <view class="grid">
          <view class="field">
            <text>奖励池</text>
            <input v-model="settings[team.id].bonusPool" class="field-input" type="number" />
          </view>
          <view class="field">
            <text>产品名额</text>
            <input v-model="settings[team.id].monthlyProductLimit" class="field-input" type="number" />
          </view>
        </view>
        <button class="primary-btn submit" @tap="saveTeam(team.id)">保存配置</button>
      </KzCard>
    </view>
  </view>
</template>

<script setup lang="ts">
import { reactive, ref } from 'vue'
import { onLoad, onShow } from '@dcloudio/uni-app'
import KzCard from '../../components/KzCard.vue'
import KzHeader from '../../components/KzHeader.vue'
import StatusTag from '../../components/StatusTag.vue'
import {
  getCaptainDashboard,
  getUploadConfig,
  reviewFeedback,
  reviewRecommendation,
  updateUploadConfig,
  updateRewardSettings,
  updateTeamSettings,
  type CaptainDashboard
} from '../../api/dui'
import { ApiError } from '../../api/request'
import { requireLogin, toast } from '../../utils/nativeData'

const tab = ref<'feedback' | 'recommend' | 'settings'>('feedback')
const dashboard = reactive<CaptainDashboard>({
  teams: [],
  pendingFeedback: [],
  pendingRecommendations: [],
  messages: []
})
const settings = reactive<Record<number, { slogan: string; bonusPool: string; monthlyProductLimit: string }>>({})
const uploadQuality = ref('50')

onLoad((query) => {
  if (query?.tab === 'recommend') tab.value = 'recommend'
  if (query?.tab === 'settings' || query?.tab === 'rewards' || query?.tab === 'certificates' || query?.tab === 'souvenirs') tab.value = 'settings'
})
onShow(load)

async function load() {
  try {
    const data = await getCaptainDashboard()
    dashboard.teams = data.teams || []
    dashboard.pendingFeedback = data.pendingFeedback || []
    dashboard.pendingRecommendations = data.pendingRecommendations || []
    dashboard.messages = data.messages || []
    const uploadConfig = await getUploadConfig()
    uploadQuality.value = String(uploadConfig.imageCompressionQuality || 50)
    for (const team of dashboard.teams) {
      settings[team.id] = {
        slogan: team.slogan || '',
        bonusPool: String(team.bonusPool || 0),
        monthlyProductLimit: String(team.monthlyProductLimit || 10)
      }
    }
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin()
    else toast('后台加载失败')
  }
}

async function handleFeedback(id: number, action: 'approved' | 'rejected' | 'supplement') {
  await reviewFeedback(id, action, action === 'supplement' ? '请补充实拍或购物截图' : '')
  toast('审核已更新')
  await load()
}

async function handleRecommendation(id: number, action: 'approved' | 'rejected' | 'supplement') {
  await reviewRecommendation(id, action, action === 'supplement' ? '请补充产品图片或渠道信息' : '')
  toast('审核已更新')
  await load()
}

async function saveUploadConfig() {
  const imageCompressionQuality = Math.min(100, Math.max(1, Math.round(Number(uploadQuality.value || 50))))
  await updateUploadConfig({ imageCompressionQuality })
  uploadQuality.value = String(imageCompressionQuality)
  toast('上传设置已保存')
}

async function saveTeam(id: number) {
  const data = settings[id]
  await updateTeamSettings(id, { slogan: data.slogan })
  await updateRewardSettings(id, {
    bonusPool: Number(data.bonusPool || 0),
    monthlyProductLimit: Number(data.monthlyProductLimit || 10)
  })
  toast('配置已保存')
  await load()
}
</script>

<style scoped>
.tabs { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12rpx; margin-bottom: 22rpx; padding: 8rpx; border-radius: 999rpx; background: rgba(255,255,255,.8); border: 1rpx solid #f0ded6; }
.tabs button { min-width: 0; height: 66rpx; border-radius: 999rpx; background: transparent; color: #73635c; font-size: 25rpx; font-weight: 800; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.tabs button.active { background: #fff0ef; border-color: #ffb5af; color: #ef4f52; }
.list { display: grid; gap: 16rpx; }
.review { background: rgba(255,255,255,.95); }
.review-head { display: flex; justify-content: space-between; gap: 14rpx; align-items: center; }
.title { color: #321f18; font-size: 32rpx; font-weight: 950; }
.desc { display: block; margin-top: 12rpx; color: #75675f; font-size: 26rpx; line-height: 1.5; }
.actions { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 12rpx; margin-top: 20rpx; }
.actions button { min-width: 0; min-height: 64rpx; padding: 0 12rpx; font-size: 24rpx; white-space: nowrap; }
.empty { color: #75675f; font-size: 27rpx; }
.field { display: flex; flex-direction: column; gap: 10rpx; margin-top: 18rpx; color: #321f18; font-size: 26rpx; font-weight: 850; }
.grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14rpx; }
.submit { width: 100%; margin-top: 20rpx; }
</style>
