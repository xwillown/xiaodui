<template>
  <view class="edit-page">
    <KzHeader title="编辑小队" :subtitle="teamName ? `正在编辑：${teamName}` : '修改小队资料、队长和展示规则'" back />

    <view v-if="loading" class="panel loading-panel">
      <text>正在加载小队资料...</text>
    </view>

    <view v-else-if="forbidden" class="panel permission-panel">
      <text class="permission-title">暂无编辑权限</text>
      <text class="permission-desc">当前账号不能编辑这个小队。</text>
      <button class="primary-btn submit" @tap="goBack()">返回后台</button>
    </view>

    <block v-else>
      <view class="panel">
        <view class="panel-head">
          <text>基础资料</text>
          <button class="plain-btn" @tap="load()">重新加载</button>
        </view>

        <view class="field">
          <text>小队名称</text>
          <input v-model="form.name" placeholder="例如：娜姐严选小队" />
        </view>
        <view class="field">
          <text>小队口号</text>
          <input v-model="form.slogan" placeholder="一句话说明这个小队" />
        </view>
        <view class="field">
          <text>小队头像</text>
          <view class="team-avatar-editor">
            <image class="team-avatar-preview" :src="teamAvatarPreview" mode="aspectFill" />
            <view class="team-avatar-actions">
              <button class="soft-btn" :disabled="uploadingAvatar" @tap="chooseAvatar()">{{ uploadingAvatar ? '上传中' : '更换头像' }}</button>
              <button v-if="form.avatarUrl" class="plain-btn" @tap="form.avatarUrl = ''">清除头像</button>
            </view>
          </view>
        </view>
      </view>

      <view class="panel">
        <view class="panel-head">
          <text>展示设置</text>
        </view>
        <view class="form-grid">
          <view class="field">
            <text>本月奖金</text>
            <input v-model="form.bonusPool" type="number" placeholder="5000" />
          </view>
          <view class="field">
            <text>对外展示上限</text>
            <input v-model="form.monthlyProductLimit" type="number" min="1" max="10" inputmode="numeric" placeholder="10（最多10）" />
          </view>
        </view>
        <view class="field switch-field">
          <view>
            <text>置顶展示</text>
            <text class="field-hint">置顶后会优先出现在小队列表中</text>
          </view>
          <switch :checked="form.isPinned" color="#ef4f52" @change="form.isPinned = Boolean($event.detail.value)" />
        </view>
      </view>

      <view class="leader-panel">
        <view class="panel-head">
          <text>选择队长</text>
          <button class="plain-btn" @tap="loadUsers()">查找用户</button>
        </view>
        <input v-model="userKeyword" class="search-input" placeholder="输入昵称或用户名搜索用户" confirm-type="search" @confirm="loadUsers()" />
        <view class="selected-leader">
          <view class="selected-leader-copy">
            <text>当前队长</text>
            <text class="leader-value">{{ selectedLeaderLabel }}</text>
          </view>
          <button v-if="form.leaderUserId" class="plain-btn clear-leader-btn" @tap="clearLeader()">清除队长</button>
        </view>
        <scroll-view scroll-x class="user-scroll" show-scrollbar="false">
          <view class="user-track">
            <button
              v-for="user in users"
              :key="user.id"
              class="user-chip"
              :class="{ active: String(user.id) === form.leaderUserId }"
              @tap="pickLeader(user)"
            >
              <text class="user-chip-avatar">{{ userInitial(user) }}</text>
              <view class="user-chip-copy">
                <text class="user-chip-name">{{ user.nickname || `用户${user.id}` }}</text>
                <text class="user-chip-id">ID {{ user.id }}</text>
              </view>
            </button>
          </view>
        </scroll-view>
      </view>

      <view class="sticky-actions">
        <button class="ghost-btn" @tap="goBack()">取消</button>
        <button class="primary-btn" :disabled="saving" @tap="save()">{{ saving ? '保存中' : '保存修改' }}</button>
      </view>
    </block>

    <AvatarCropper
      :visible="cropperVisible"
      :src="pendingAvatarPath"
      @cancel="closeCropper()"
      @cropped="uploadCroppedAvatar($event)"
    />
  </view>
</template>

<script setup lang="ts">
import { computed, reactive, ref } from 'vue'
import { onLoad } from '@dcloudio/uni-app'
import AvatarCropper from '../../components/AvatarCropper.vue'
import KzHeader from '../../components/KzHeader.vue'
import {
  getAdminTeam,
  getAdminUsers,
  updateAdminTeam,
  uploadImage,
  type AdminTeam,
  type AdminUser
} from '../../api/dui'
import { ApiError } from '../../api/request'
import { normalizeImageUrl, requireLogin, toast } from '../../utils/nativeData'

const teamId = ref(0)
const teamName = ref('')
const users = ref<AdminUser[]>([])
const userKeyword = ref('')
const loading = ref(true)
const saving = ref(false)
const forbidden = ref(false)
const uploadingAvatar = ref(false)
const cropperVisible = ref(false)
const pendingAvatarPath = ref('')
const form = reactive({
  name: '',
  avatarUrl: '',
  slogan: '',
  bonusPool: '5000',
  monthlyProductLimit: '10',
  leaderUserId: '',
  leaderNickname: '',
  isPinned: false
})

const teamAvatarPreview = computed(() => normalizeImageUrl(form.avatarUrl, '/static/mine/images/leader-xiaofeng.png'))
const selectedLeaderLabel = computed(() => {
  if (form.leaderUserId) return `${form.leaderNickname || '用户'}（ID ${form.leaderUserId}）`
  return '未设置'
})

onLoad((options) => {
  teamId.value = Number(options?.id || 0)
  if (!teamId.value) {
    forbidden.value = true
    loading.value = false
    toast('小队不存在')
    return
  }
  load()
  loadUsers()
})

function clampMonthlyProductLimit(value: string | number) {
  const parsed = Number(value || 10)
  if (!Number.isFinite(parsed)) return 10
  return Math.min(Math.max(Math.floor(parsed), 1), 10)
}

async function load() {
  loading.value = true
  try {
    forbidden.value = false
    const team = await getAdminTeam(teamId.value)
    fillForm(team)
  } catch (error) {
    handleError(error, '小队资料加载失败')
  } finally {
    loading.value = false
  }
}

function fillForm(team: AdminTeam) {
  teamName.value = team.name || ''
  form.name = team.name || ''
  form.avatarUrl = team.avatarUrl || ''
  form.slogan = team.slogan || ''
  form.bonusPool = String(team.bonusPool || 0)
  form.monthlyProductLimit = String(clampMonthlyProductLimit(team.monthlyProductLimit || 10))
  form.leaderUserId = team.leaderUserId ? String(team.leaderUserId) : ''
  form.leaderNickname = team.leaderNickname || ''
  form.isPinned = Number(team.isPinned || team.pinned || 0) === 1
}

async function loadUsers() {
  try {
    users.value = await getAdminUsers(userKeyword.value.trim())
  } catch (error) {
    handleError(error, '用户加载失败')
  }
}

function pickLeader(user: AdminUser) {
  form.leaderUserId = String(user.id)
  form.leaderNickname = user.nickname || `用户${user.id}`
  toast(`已选择 ${form.leaderNickname}`)
}

function clearLeader() {
  form.leaderUserId = ''
  form.leaderNickname = ''
  toast('已清除队长，保存后生效')
}

function userInitial(user: AdminUser) {
  const name = String(user.nickname || user.phone || user.id || '队').trim()
  return name.slice(0, 1).toUpperCase()
}

function chooseAvatar() {
  uni.chooseImage({
    count: 1,
    sizeType: ['compressed'],
    sourceType: ['album', 'camera'],
    success: (result) => {
      const filePath = result.tempFilePaths?.[0]
      if (!filePath) return
      pendingAvatarPath.value = filePath
      cropperVisible.value = true
    }
  })
}

function closeCropper() {
  if (uploadingAvatar.value) return
  cropperVisible.value = false
  pendingAvatarPath.value = ''
}

async function uploadCroppedAvatar(filePath: string) {
  cropperVisible.value = false
  pendingAvatarPath.value = ''
  uploadingAvatar.value = true
  uni.showLoading({ title: '上传中' })
  try {
    const file = await uploadImage(filePath, { kind: 'team-avatar' })
    form.avatarUrl = file.url
    toast('头像已上传')
  } catch (error) {
    handleError(error, '头像上传失败')
  } finally {
    uni.hideLoading()
    uploadingAvatar.value = false
  }
}

async function save() {
  if (!form.name.trim()) {
    toast('请输入小队名称')
    return
  }
  saving.value = true
  try {
    const monthlyProductLimit = clampMonthlyProductLimit(form.monthlyProductLimit)
    await updateAdminTeam(teamId.value, {
      name: form.name.trim(),
      avatarUrl: form.avatarUrl.trim(),
      slogan: form.slogan.trim(),
      bonusPool: Number(form.bonusPool || 0),
      monthlyProductLimit,
      leaderUserId: form.leaderUserId ? Number(form.leaderUserId) : null,
      isPinned: form.isPinned ? 1 : 0
    })
    toast('小队已更新')
    setTimeout(() => {
      uni.navigateBack()
    }, 500)
  } catch (error) {
    handleError(error, '保存失败')
  } finally {
    saving.value = false
  }
}

function handleError(error: unknown, message: string) {
  if (error instanceof ApiError && error.statusCode === 401) requireLogin(`/pages/admin-team-edit/index?id=${teamId.value}`)
  else if (error instanceof ApiError && error.statusCode === 403) {
    forbidden.value = true
    toast('暂无编辑权限')
  } else if (error instanceof ApiError && error.statusCode === 404) {
    forbidden.value = true
    toast('小队不存在')
  } else if (error instanceof ApiError && error.message) toast(error.message)
  else toast(message)
}

function goBack() {
  uni.navigateBack()
}
</script>

<style scoped>
.edit-page {
  min-height: 100vh;
  padding: 28rpx 24rpx calc(170rpx + env(safe-area-inset-bottom));
  background: linear-gradient(180deg, #fff8f2, #fffdfb 54%, #fff7f1);
  color: #321a12;
}

.panel,
.leader-panel {
  margin-bottom: 22rpx;
  padding: 22rpx;
  border: 1rpx solid #f0ded6;
  border-radius: 20rpx;
  background: rgba(255, 255, 255, .94);
  box-shadow: 0 12rpx 32rpx rgba(112, 54, 30, .06);
}

.loading-panel,
.permission-panel {
  display: flex;
  flex-direction: column;
  gap: 14rpx;
}

.permission-title {
  color: #321a12;
  font-size: 32rpx;
  font-weight: 950;
}

.permission-desc {
  color: #786962;
  font-size: 26rpx;
  line-height: 1.45;
}

.panel-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16rpx;
  margin-bottom: 18rpx;
}

.panel-head text {
  font-size: 32rpx;
  font-weight: 950;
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

.field input,
.search-input {
  height: 72rpx;
  padding: 0 20rpx;
  border: 1rpx solid #eadbd2;
  border-radius: 16rpx;
  background: #fff;
  color: #321a12;
  font-size: 26rpx;
  box-sizing: border-box;
}

.field-hint {
  display: block;
  margin-top: 6rpx;
  color: #9a8a83 !important;
  font-size: 21rpx !important;
  font-weight: 500 !important;
  line-height: 1.35;
}

.form-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14rpx;
}

.switch-field {
  flex-direction: row;
  align-items: center;
  justify-content: space-between;
  gap: 18rpx;
}

.team-avatar-editor {
  display: flex;
  align-items: center;
  gap: 20rpx;
  padding: 18rpx;
  border: 1rpx solid #f0ded6;
  border-radius: 18rpx;
  background: #fff9f6;
}

.team-avatar-preview {
  width: 92rpx;
  height: 92rpx;
  flex: 0 0 92rpx;
  border-radius: 50%;
  box-shadow: 0 8rpx 18rpx rgba(86, 45, 31, .12);
}

.team-avatar-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 12rpx;
}

.selected-leader {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16rpx;
  margin-top: 16rpx;
  padding: 14rpx 18rpx;
  border-radius: 16rpx;
  background: #fff8f5;
}

.selected-leader-copy {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 6rpx;
}

.selected-leader-copy text {
  color: #8a7770;
  font-size: 23rpx;
  font-weight: 800;
}

.leader-value {
  min-width: 0;
  color: #3d2118;
  font-size: 25rpx;
  font-weight: 950;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.clear-leader-btn {
  flex: 0 0 auto;
  min-width: 128rpx;
}

.user-scroll {
  width: 100%;
  height: 104rpx;
  margin-top: 16rpx;
  white-space: nowrap;
}

.user-track {
  display: flex;
  gap: 14rpx;
  height: 100rpx;
  padding: 2rpx 4rpx 6rpx 0;
}

.user-chip {
  flex: 0 0 auto;
  width: 254rpx;
  height: 86rpx;
  padding: 0 18rpx;
  border: 1rpx solid #f2ddd5;
  border-radius: 18rpx;
  background: linear-gradient(180deg, #fffdfb 0%, #fff7f4 100%);
  color: #3d2118;
  display: flex;
  flex-direction: row;
  justify-content: center;
  align-items: center;
  gap: 14rpx;
  box-shadow: 0 8rpx 20rpx rgba(86, 45, 31, .06);
}

.user-chip.active {
  border-color: #ffaaa4;
  background: #fff0ef;
}

.user-chip::after {
  border: 0;
}

.user-chip-avatar {
  flex: 0 0 46rpx;
  width: 46rpx;
  height: 46rpx;
  border-radius: 50%;
  background: #ffefed;
  color: #ef4f52;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 23rpx;
  font-weight: 950;
}

.user-chip-copy {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  justify-content: center;
  line-height: 1.15;
}

.user-chip-name,
.user-chip-id {
  width: 100%;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.user-chip-name {
  color: #3d2118;
  font-size: 24rpx;
  font-weight: 900;
}

.user-chip-id {
  margin-top: 6rpx;
  color: #ef4f52;
  font-size: 20rpx;
  font-weight: 850;
}

.plain-btn,
.soft-btn,
.ghost-btn,
.primary-btn {
  margin: 0;
  border: 0;
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
}

.plain-btn,
.soft-btn {
  min-width: 128rpx;
  height: 54rpx;
  padding: 0 18rpx;
  border-radius: 999rpx;
  background: #fff7f3;
  color: #9b6a50;
  font-size: 23rpx;
  font-weight: 800;
}

.primary-btn {
  height: 82rpx;
  border-radius: 999rpx;
  background: linear-gradient(135deg, #ff6862, #ef4f52);
  color: #fff;
  font-size: 28rpx;
  font-weight: 950;
  box-shadow: 0 16rpx 28rpx rgba(239, 79, 82, .18);
}

.ghost-btn {
  height: 82rpx;
  border-radius: 999rpx;
  background: #fff7f3;
  color: #9b6a50;
  font-size: 27rpx;
  font-weight: 900;
}

.submit {
  width: 100%;
  margin-top: 24rpx;
}

.sticky-actions {
  position: fixed;
  left: 0;
  right: 0;
  bottom: 0;
  z-index: 20;
  display: grid;
  grid-template-columns: 180rpx 1fr;
  gap: 16rpx;
  padding: 18rpx 24rpx calc(18rpx + env(safe-area-inset-bottom));
  border-top: 1rpx solid #f0ded6;
  background: rgba(255, 250, 246, .96);
  box-shadow: 0 -12rpx 34rpx rgba(86, 45, 31, .08);
}
</style>
