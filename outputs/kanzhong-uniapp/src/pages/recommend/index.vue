<template>
  <view class="plain-page">
    <KzHeader title="推荐产品" subtitle="把你正在用或觉得值得的小物提交给队长确认" back />
    <KzCard class="form">
      <view class="accent-line" />
      <view class="field">
        <text class="label">提交给小队</text>
        <picker v-if="joinedTeams.length" :range="teamNames" :value="teamIndex" @change="onPickTeam($event)">
          <view class="field-input picker-value">{{ selectedTeam?.name || '请选择小队' }}</view>
        </picker>
        <view v-else class="empty-team">
          <text>你还没有加入小队，加入后才能提交产品推荐。</text>
          <button class="ghost-btn" @tap="go('/pages/team/index')">去加入</button>
        </view>
      </view>
      <view class="field">
        <text class="label">产品名称</text>
        <input v-model="form.name" class="field-input" placeholder="请填写产品名称" />
      </view>
      <view class="field">
        <text class="label">产品品类</text>
        <input v-model="form.category" class="field-input" placeholder="护肤美妆 / 家居日用 / 健康滋补" />
      </view>
      <view class="field">
        <text class="label">购买渠道</text>
        <input v-model="form.channel" class="field-input" placeholder="例如：天猫 / 京东 / 线下门店" />
      </view>
      <view class="field">
        <text class="label">参考价格</text>
        <input v-model="form.referencePrice" class="field-input" placeholder="例如：￥89 / 129元" />
      </view>
      <view class="field">
        <text class="label">推荐理由</text>
        <textarea v-model="form.reason" class="field-textarea" maxlength="300" placeholder="为什么想推荐给小队？" />
      </view>
      <view class="chips">
        <button v-for="item in relations" :key="item" :class="{ active: form.relation === item }" @tap="form.relation = item">{{ item }}</button>
      </view>
      <button class="primary-btn submit" :disabled="submitting || !joinedTeams.length" @tap="submit()">{{ submitting ? '提交中' : '提交给队长确认' }}</button>
    </KzCard>
  </view>
</template>

<script setup lang="ts">
import { computed, reactive, ref } from 'vue'
import { onLoad, onShow } from '@dcloudio/uni-app'
import KzCard from '../../components/KzCard.vue'
import KzHeader from '../../components/KzHeader.vue'
import { getTeams, submitProductRecommendation, type Team } from '../../api/dui'
import { ApiError } from '../../api/request'
import { requireLogin, toast } from '../../utils/nativeData'

const relations = ['我用过', '想买', '朋友推荐']
const joinedTeams = ref<Team[]>([])
const teamIndex = ref(0)
const requestedTeamId = ref(0)
const submitting = ref(false)
const form = reactive({
  teamId: 0,
  name: '',
  category: '',
  channel: '',
  referencePrice: '',
  reason: '',
  relation: '我用过'
})

const teamNames = computed(() => joinedTeams.value.map(team => team.name))
const selectedTeam = computed(() => joinedTeams.value[teamIndex.value] || null)

onLoad((query) => {
  requestedTeamId.value = Number(query?.teamId || 0)
})
onShow(loadTeams)

async function loadTeams() {
  try {
    const teams = await getTeams()
    joinedTeams.value = teams.filter(team => Number(team.joined) === 1 || Boolean(team.role))
    const found = requestedTeamId.value
      ? joinedTeams.value.findIndex(team => team.id === requestedTeamId.value)
      : -1
    teamIndex.value = found >= 0 ? found : 0
    form.teamId = selectedTeam.value?.id || 0
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin('/pages/recommend/index')
    else toast('小队加载失败')
  }
}

function onPickTeam(event: any) {
  teamIndex.value = Number(event.detail.value || 0)
  form.teamId = selectedTeam.value?.id || 0
}

async function submit() {
  if (submitting.value) return
  form.teamId = selectedTeam.value?.id || 0
  if (!form.teamId) return toast('请先选择小队')
  if (!form.name.trim()) return toast('请填写产品名称')
  if (!form.reason.trim()) return toast('请填写推荐理由')
  submitting.value = true
  try {
    await submitProductRecommendation(form)
    uni.redirectTo({ url: '/pages/native-page/index?key=recommend-submit-success' })
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin()
    else if (error instanceof ApiError && error.message) toast(error.message)
    else toast('提交失败')
  } finally {
    submitting.value = false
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
.form {
  position: relative;
  display: flex;
  flex-direction: column;
  gap: 22rpx;
  background: rgba(255,255,255,.95);
}
.accent-line { width: 82rpx; height: 10rpx; border-radius: 999rpx; background: #ef4f52; }
.field { display: flex; flex-direction: column; gap: 12rpx; }
.label { color: #321f18; font-size: 28rpx; font-weight: 900; }
.picker-value { display: flex; align-items: center; color: #321f18; font-weight: 850; }
.empty-team { display: flex; align-items: center; justify-content: space-between; gap: 16rpx; padding: 18rpx; border-radius: 16rpx; background: #fff8f3; color: #7d6d64; font-size: 24rpx; line-height: 1.45; }
.empty-team text { min-width: 0; }
.empty-team .ghost-btn { flex: 0 0 150rpx; height: 58rpx; font-size: 23rpx; }
.chips { display: flex; gap: 12rpx; flex-wrap: wrap; }
.chips button { min-width: 0; height: 64rpx; padding: 0 24rpx; border-radius: 999rpx; border: 1rpx solid #eadbd2; background: #fff; color: #675850; font-size: 26rpx; white-space: nowrap; }
.chips button.active { color: #ef4f52; border-color: #ffb5af; background: #fff0ef; font-weight: 900; }
.submit { width: 100%; }
</style>
