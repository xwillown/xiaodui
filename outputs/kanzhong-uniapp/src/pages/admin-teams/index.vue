<template>
  <view class="admin-page">
    <KzHeader title="管理小队" subtitle="添加小队、删除小队、设置小队队长" back />

    <view class="search-card">
      <input v-model="keyword" class="search-input" placeholder="搜索小队名称、口号、队长手机号" confirm-type="search" @confirm="load" />
      <button class="search-btn" @tap="load">搜索</button>
    </view>

    <view class="panel">
      <view class="panel-head">
        <text>{{ editingId ? '编辑小队' : '添加小队' }}</text>
        <button v-if="editingId" class="plain-btn" @tap="resetForm">取消编辑</button>
      </view>

      <view class="field">
        <text>小队名称</text>
        <input v-model="form.name" placeholder="例如：娜姐严选小队" />
      </view>
      <view class="field">
        <text>小队口号</text>
        <input v-model="form.slogan" placeholder="一句话说明这个小队" />
      </view>
      <view class="form-grid">
        <view class="field">
          <text>本月奖金</text>
          <input v-model="form.bonusPool" type="number" placeholder="5000" />
        </view>
        <view class="field">
          <text>活动产品</text>
          <input v-model="form.monthlyProductLimit" type="number" placeholder="10" />
        </view>
      </view>
      <view class="form-grid">
        <view class="field">
          <text>队长用户 ID</text>
          <input v-model="form.leaderUserId" type="number" placeholder="可先不填" />
        </view>
        <view class="field">
          <text>置顶展示</text>
          <switch :checked="form.isPinned" color="#ef4f52" @change="form.isPinned = Boolean($event.detail.value)" />
        </view>
      </view>

      <button class="primary-btn submit" :disabled="saving" @tap="saveTeam">
        {{ saving ? '保存中' : editingId ? '保存修改' : '添加小队' }}
      </button>
    </view>

    <view class="leader-panel">
      <view class="panel-head">
        <text>选择队长</text>
        <button class="plain-btn" @tap="loadUsers">查找用户</button>
      </view>
      <input v-model="userKeyword" class="search-input" placeholder="输入昵称或手机号搜索用户" confirm-type="search" @confirm="loadUsers" />
      <scroll-view scroll-x class="user-scroll" show-scrollbar="false">
        <view class="user-track">
          <button v-for="user in users" :key="user.id" class="user-chip" @tap="pickLeader(user)">
            <text>{{ user.nickname || `用户${user.id}` }}</text>
            <b>ID {{ user.id }}</b>
          </button>
        </view>
      </scroll-view>
    </view>

    <view class="list-head">
      <text>小队列表</text>
      <text>{{ teams.length }} 个</text>
    </view>

    <view class="team-list">
      <view v-for="team in teams" :key="team.id" class="team-row">
        <view class="team-copy">
          <view class="team-title-line">
            <text class="team-title">{{ team.name }}</text>
            <text v-if="team.isPinned" class="pin">置顶</text>
          </view>
          <text class="team-slogan">{{ team.slogan || '暂无口号' }}</text>
          <view class="team-meta">
            <text>{{ Number(team.realMemberCount ?? team.memberCount ?? 0) }} 人加入</text>
            <text>奖金 ¥{{ Number(team.bonusPool || 0).toLocaleString() }}</text>
            <text>队长：{{ team.leaderNickname || '未设置' }}</text>
          </view>
        </view>

        <view class="row-actions">
          <button class="soft-btn" @tap="editTeam(team)">编辑</button>
          <button class="soft-btn" @tap="clearLeader(team)">清队长</button>
          <button class="danger-btn" @tap="removeTeam(team)">删除</button>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { reactive, ref } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import KzHeader from '../../components/KzHeader.vue'
import {
  createAdminTeam,
  deleteAdminTeam,
  getAdminTeams,
  getAdminUsers,
  setAdminTeamLeader,
  updateAdminTeam,
  type AdminTeam,
  type AdminUser
} from '../../api/dui'
import { ApiError } from '../../api/request'
import { requireLogin, toast } from '../../utils/nativeData'

const teams = ref<AdminTeam[]>([])
const users = ref<AdminUser[]>([])
const keyword = ref('')
const userKeyword = ref('')
const saving = ref(false)
const editingId = ref<number | null>(null)
const form = reactive({
  name: '',
  slogan: '',
  bonusPool: '5000',
  monthlyProductLimit: '10',
  leaderUserId: '',
  isPinned: false
})

onShow(async () => {
  await load()
  await loadUsers()
})

async function load() {
  try {
    teams.value = await getAdminTeams(keyword.value.trim())
  } catch (error) {
    handleAuthError(error, '小队加载失败')
  }
}

async function loadUsers() {
  try {
    users.value = await getAdminUsers(userKeyword.value.trim())
  } catch (error) {
    handleAuthError(error, '用户加载失败')
  }
}

function pickLeader(user: AdminUser) {
  form.leaderUserId = String(user.id)
  toast(`已选择 ${user.nickname || `用户${user.id}`}`)
}

function editTeam(team: AdminTeam) {
  editingId.value = team.id
  form.name = team.name || ''
  form.slogan = team.slogan || ''
  form.bonusPool = String(team.bonusPool || 0)
  form.monthlyProductLimit = String(team.monthlyProductLimit || 10)
  form.leaderUserId = team.leaderUserId ? String(team.leaderUserId) : ''
  form.isPinned = Number(team.isPinned || team.pinned || 0) === 1
}

function resetForm() {
  editingId.value = null
  form.name = ''
  form.slogan = ''
  form.bonusPool = '5000'
  form.monthlyProductLimit = '10'
  form.leaderUserId = ''
  form.isPinned = false
}

async function saveTeam() {
  if (!form.name.trim()) {
    toast('请输入小队名称')
    return
  }
  saving.value = true
  try {
    const payload = {
      name: form.name.trim(),
      slogan: form.slogan.trim(),
      bonusPool: Number(form.bonusPool || 0),
      monthlyProductLimit: Number(form.monthlyProductLimit || 10),
      leaderUserId: form.leaderUserId ? Number(form.leaderUserId) : null,
      isPinned: form.isPinned ? 1 : 0
    }
    if (editingId.value) await updateAdminTeam(editingId.value, payload)
    else await createAdminTeam(payload)
    toast(editingId.value ? '小队已更新' : '小队已添加')
    resetForm()
    await load()
  } catch (error) {
    handleAuthError(error, '保存失败')
  } finally {
    saving.value = false
  }
}

function clearLeader(team: AdminTeam) {
  uni.showModal({
    title: '清除队长',
    content: `确定清除「${team.name}」的队长吗？`,
    confirmText: '清除',
    confirmColor: '#ef4f52',
    success: async (res) => {
      if (!res.confirm) return
      try {
        await setAdminTeamLeader(team.id, null)
        toast('队长已清除')
        await load()
      } catch (error) {
        handleAuthError(error, '操作失败')
      }
    }
  })
}

function removeTeam(team: AdminTeam) {
  uni.showModal({
    title: '删除小队',
    content: `删除「${team.name}」后，小队成员关系会一起移除。确定删除吗？`,
    confirmText: '删除',
    confirmColor: '#ef4f52',
    success: async (res) => {
      if (!res.confirm) return
      try {
        await deleteAdminTeam(team.id)
        toast('小队已删除')
        if (editingId.value === team.id) resetForm()
        await load()
      } catch (error) {
        handleAuthError(error, '删除失败')
      }
    }
  })
}

function handleAuthError(error: unknown, message: string) {
  if (error instanceof ApiError && error.statusCode === 401) requireLogin()
  else if (error instanceof ApiError && error.statusCode === 403) toast('只有管理员可以操作')
  else toast(message)
}
</script>

<style scoped>
.admin-page {
  min-height: 100vh;
  padding: 28rpx 24rpx calc(160rpx + env(safe-area-inset-bottom));
  background: linear-gradient(180deg, #fff8f2, #fffdfb 54%, #fff7f1);
  color: #321a12;
}

.search-card,
.panel,
.leader-panel,
.team-row {
  border: 1rpx solid #f0ded6;
  border-radius: 20rpx;
  background: rgba(255, 255, 255, .94);
  box-shadow: 0 12rpx 32rpx rgba(112, 54, 30, .06);
}

.search-card {
  display: flex;
  gap: 14rpx;
  padding: 14rpx;
  margin-bottom: 18rpx;
}

.search-input {
  min-width: 0;
  flex: 1;
  height: 72rpx;
  padding: 0 22rpx;
  border: 1rpx solid #eadbd2;
  border-radius: 16rpx;
  background: #fff;
  color: #321a12;
  font-size: 26rpx;
  box-sizing: border-box;
}

.search-btn,
.plain-btn,
.soft-btn,
.danger-btn,
.primary-btn {
  margin: 0;
  border: 0;
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
}

.search-btn {
  width: 128rpx;
  height: 72rpx;
  border-radius: 16rpx;
  background: #fff0ef;
  color: #ef4f52;
  font-size: 25rpx;
  font-weight: 900;
}

.panel,
.leader-panel {
  padding: 22rpx;
  margin-bottom: 22rpx;
}

.panel-head,
.list-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16rpx;
  margin-bottom: 18rpx;
}

.panel-head text,
.list-head text:first-child {
  font-size: 32rpx;
  font-weight: 950;
}

.list-head text:last-child {
  color: #8a7770;
  font-size: 24rpx;
}

.plain-btn {
  min-width: 128rpx;
  height: 54rpx;
  padding: 0 18rpx;
  border-radius: 999rpx;
  background: #fff7f3;
  color: #9b6a50;
  font-size: 23rpx;
  font-weight: 800;
}

.field {
  display: flex;
  flex-direction: column;
  gap: 10rpx;
  margin-top: 16rpx;
}

.field text {
  color: #4a332b;
  font-size: 25rpx;
  font-weight: 850;
}

.field input {
  height: 72rpx;
  padding: 0 20rpx;
  border: 1rpx solid #eadbd2;
  border-radius: 16rpx;
  background: #fff;
  font-size: 26rpx;
  box-sizing: border-box;
}

.form-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14rpx;
}

.submit {
  width: 100%;
  height: 82rpx;
  margin-top: 24rpx;
  border-radius: 999rpx;
  background: linear-gradient(135deg, #ff6862, #ef4f52);
  color: #fff;
  font-size: 28rpx;
  font-weight: 950;
  box-shadow: 0 16rpx 28rpx rgba(239, 79, 82, .18);
}

.user-scroll {
  width: 100%;
  margin-top: 16rpx;
  white-space: nowrap;
}

.user-track {
  display: flex;
  gap: 12rpx;
  padding-bottom: 4rpx;
}

.user-chip {
  flex: 0 0 auto;
  min-width: 178rpx;
  max-width: 240rpx;
  height: 72rpx;
  padding: 0 18rpx;
  border: 1rpx solid #ffd6d2;
  border-radius: 999rpx;
  background: #fff8f7;
  color: #3d2118;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: flex-start;
}

.user-chip text,
.user-chip b {
  max-width: 100%;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.user-chip text {
  font-size: 24rpx;
  font-weight: 850;
}

.user-chip b {
  color: #ef4f52;
  font-size: 20rpx;
}

.team-list {
  display: grid;
  gap: 16rpx;
}

.team-row {
  padding: 22rpx;
}

.team-title-line {
  display: flex;
  align-items: flex-start;
  gap: 12rpx;
}

.team-title {
  flex: 1;
  min-width: 0;
  color: #30180f;
  font-size: 32rpx;
  font-weight: 950;
  line-height: 1.25;
  white-space: normal;
  word-break: break-all;
}

.pin {
  flex: 0 0 auto;
  padding: 5rpx 12rpx;
  border-radius: 999rpx;
  background: #fff0d8;
  color: #c87824;
  font-size: 21rpx;
  font-weight: 900;
}

.team-slogan {
  display: block;
  margin-top: 8rpx;
  color: #786962;
  font-size: 25rpx;
  line-height: 1.45;
}

.team-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 10rpx 18rpx;
  margin-top: 14rpx;
  color: #8a7770;
  font-size: 23rpx;
}

.row-actions {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12rpx;
  margin-top: 18rpx;
}

.soft-btn,
.danger-btn {
  height: 64rpx;
  border-radius: 999rpx;
  font-size: 24rpx;
  font-weight: 900;
}

.soft-btn {
  background: #fff7f3;
  color: #9b6a50;
}

.danger-btn {
  background: #fff0ef;
  color: #ef4f52;
}
</style>
