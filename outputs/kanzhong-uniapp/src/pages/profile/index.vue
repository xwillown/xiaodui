<template>
  <view class="plain-page">
    <KzHeader title="个人资料" subtitle="管理头像、昵称和账号信息" back />

    <KzCard class="profile-card">
      <view class="avatar-row">
        <image class="avatar" :src="normalizeImageUrl(form.avatarUrl, '/static/mine/images/default-avatar.png')" mode="aspectFill" />
        <view class="avatar-copy">
          <text class="name">{{ user?.nickname || '小队成员' }}</text>
          <text class="meta">用户名：{{ user?.phone || '-' }}</text>
          <text class="meta">身份：{{ roleText(user?.role) }} · {{ user?.levelName || '普通会员' }}</text>
          <button class="avatar-btn" :disabled="uploadingAvatar" @tap="chooseAvatar()">{{ uploadingAvatar ? '上传中' : '更换头像' }}</button>
        </view>
      </view>

      <view class="field">
        <text>昵称</text>
        <input v-model="form.nickname" maxlength="24" placeholder="请输入 2-24 位昵称" />
      </view>
      <button class="primary-btn submit" :disabled="saving" @tap="save()">{{ saving ? '保存中' : '保存资料' }}</button>
    </KzCard>

    <KzCard class="account-card">
      <view>
        <text class="settings-desc">退出后需要重新登录才能查看小队身份和记录。</text>
      </view>
      <button class="logout-btn" @tap="handleLogout()">退出登录</button>
    </KzCard>

    <AvatarCropper
      :visible="cropperVisible"
      :src="pendingAvatarPath"
      @cancel="closeCropper()"
      @cropped="uploadCroppedAvatar($event)"
    />
  </view>
</template>

<script setup lang="ts">
import { reactive, ref } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import KzCard from '../../components/KzCard.vue'
import KzHeader from '../../components/KzHeader.vue'
import AvatarCropper from '../../components/AvatarCropper.vue'
import { getMineSummary, updateMyProfile, uploadImage, type User } from '../../api/dui'
import { ApiError } from '../../api/request'
import { clearSession, getToken, setSession } from '../../api/request'
import { normalizeImageUrl, requireLogin, toast } from '../../utils/nativeData'

const user = ref<User | null>(null)
const saving = ref(false)
const uploadingAvatar = ref(false)
const cropperVisible = ref(false)
const pendingAvatarPath = ref('')
const form = reactive({
  nickname: '',
  avatarUrl: ''
})

onShow(load)

async function load() {
  try {
    const data = await getMineSummary()
    user.value = data.user
    form.nickname = data.user.nickname || ''
    form.avatarUrl = data.user.avatarUrl || ''
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin('/pages/profile/index')
    else toast('资料加载失败')
  }
}

async function save() {
  const nickname = form.nickname.trim()
  if (nickname.length < 2 || nickname.length > 24) return toast('昵称需为 2-24 个字符')
  saving.value = true
  try {
    const updated = await updateMyProfile({ nickname, avatarUrl: form.avatarUrl.trim() })
    user.value = updated
    setSession(getToken(), updated)
    toast('资料已保存')
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin('/pages/profile/index')
    else if (error instanceof ApiError && error.message) toast(error.message)
    else toast('保存失败')
  } finally {
    saving.value = false
  }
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
  cropperVisible.value = false
  pendingAvatarPath.value = ''
}

async function uploadCroppedAvatar(filePath: string) {
  cropperVisible.value = false
  pendingAvatarPath.value = ''
  uploadingAvatar.value = true
  uni.showLoading({ title: '上传中' })
  try {
    const file = await uploadImage(filePath, { kind: 'avatar' })
    const nickname = form.nickname.trim() || user.value?.nickname || '小队成员'
    const updated = await updateMyProfile({ nickname, avatarUrl: file.url })
    user.value = updated
    form.nickname = updated.nickname || nickname
    form.avatarUrl = updated.avatarUrl || file.url
    setSession(getToken(), updated)
    toast('头像已保存')
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin('/pages/profile/index')
    else toast('头像上传失败')
  } finally {
    uni.hideLoading()
    uploadingAvatar.value = false
  }
}

function roleText(role?: string) {
  if (role === 'admin') return '管理员'
  if (role === 'captain') return '队长'
  return '队员'
}

function handleLogout() {
  if (!getToken()) {
    uni.reLaunch({ url: '/pages/mine/index?logout=1' })
    return
  }
  uni.showModal({
    title: '退出登录',
    content: '退出后将清除当前账号登录状态，是否继续？',
    confirmText: '退出',
    confirmColor: '#ef4f52',
    success(result) {
      if (!result.confirm) return
      clearSession()
      uni.showToast({ title: '已退出登录', icon: 'none' })
      setTimeout(() => {
        uni.reLaunch({ url: '/pages/mine/index?logout=1' })
      }, 250)
    }
  })
}
</script>

<style scoped>
.profile-card,
.account-card { background: rgba(255,255,255,.95); }
.avatar-row { display: grid; grid-template-columns: 112rpx minmax(0, 1fr); gap: 20rpx; align-items: center; }
.avatar { width: 112rpx; height: 112rpx; border-radius: 50%; background: #f6ede8; border: 4rpx solid #fff; }
.avatar-copy { min-width: 0; }
.name { display: block; color: #321f18; font-size: 34rpx; font-weight: 950; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.meta { display: block; margin-top: 8rpx; color: #887971; font-size: 24rpx; line-height: 1.35; }
.avatar-btn {
  width: 160rpx;
  height: 54rpx;
  margin: 14rpx 0 0;
  border-radius: 999rpx;
  background: #fff0ef;
  color: #ef4f52;
  font-size: 23rpx;
  font-weight: 900;
  line-height: 54rpx;
}
.avatar-btn::after { border: 0; }
.field { display: flex; flex-direction: column; gap: 12rpx; margin-top: 24rpx; color: #321f18; font-size: 27rpx; font-weight: 900; }
.field input { width: 100%; min-height: 78rpx; padding: 0 22rpx; border-radius: 16rpx; background: #fff8f3; border: 1rpx solid #f0ded6; box-sizing: border-box; color: #321f18; font-size: 27rpx; font-weight: 700; }
.submit { width: 100%; margin-top: 28rpx; }
.account-card { margin-top: 18rpx; display: flex; align-items: center; justify-content: space-between; gap: 18rpx; }
.settings-desc { display: block; }
.settings-desc { color: #7d6d64; font-size: 23rpx; line-height: 1.35; }
.logout-btn { flex: 0 0 170rpx; height: 64rpx; border-radius: 999rpx; background: #fff0ef; color: #ef4f52; font-size: 24rpx; font-weight: 900; }
.logout-btn::after { border: 0; }
</style>
