<template>
  <view class="plain-page">
    <KzHeader title="队长后台" subtitle="审核反馈、确认产品推荐、配置小队活动" back />

    <scroll-view scroll-x class="tabs-scroll" show-scrollbar="false">
      <view class="tabs">
        <button :class="{ active: tab === 'feedback' }" @tap="tab = 'feedback'">反馈审核</button>
        <button :class="{ active: tab === 'recommend' }" @tap="tab = 'recommend'">产品审核</button>
        <button :class="{ active: tab === 'proof' }" @tap="tab = 'proof'">实拍审核</button>
        <button :class="{ active: tab === 'souvenir' }" @tap="tab = 'souvenir'">纪念品</button>
        <button :class="{ active: tab === 'photo' }" @tap="tab = 'photo'">形象照</button>
        <button :class="{ active: tab === 'settings' }" @tap="tab = 'settings'">小队配置</button>
      </view>
    </scroll-view>

    <KzCard v-if="forbidden" class="permission-card">
      <text class="title">暂无队长权限</text>
      <text class="desc">当前账号不是队长或管理员，不能查看审核与小队配置。</text>
      <button class="primary-btn submit" @tap="go('/pages/team/index')">返回小队</button>
    </KzCard>

    <view v-else-if="tab === 'feedback'" class="list">
      <KzCard v-for="item in dashboard.pendingFeedback" :key="item.id" class="review">
        <view class="review-head">
          <view class="title-wrap">
            <text class="title">{{ item.productName || '产品反馈' }}</text>
            <text class="meta">{{ item.teamName || '未绑定小队' }} · {{ memberName(item) }}</text>
          </view>
          <StatusTag :status="item.status" />
        </view>
        <view class="audit-details">
          <view class="detail-row">
            <text class="detail-label">使用时长</text>
            <text class="detail-value">{{ item.duration || '未填写' }}</text>
          </view>
          <view class="detail-row">
            <text class="detail-label">喜欢</text>
            <text class="detail-value">{{ item.likes || '未填写' }}</text>
          </view>
          <view class="detail-row">
            <text class="detail-label">不喜欢</text>
            <text class="detail-value">{{ item.dislikes || '未填写' }}</text>
          </view>
          <view v-if="item.reviewNote" class="detail-row">
            <text class="detail-label">审核备注</text>
            <text class="detail-value">{{ item.reviewNote }}</text>
          </view>
        </view>
        <view v-if="imageList(item.imageUrls).length || imageList(item.proofUrls).length" class="evidence">
          <view v-if="imageList(item.imageUrls).length" class="evidence-group">
            <text>实拍图</text>
            <view class="thumbs">
              <image v-for="src in imageList(item.imageUrls)" :key="src" :src="src" mode="aspectFill" @tap="previewImages(imageList(item.imageUrls), src)" />
            </view>
          </view>
          <view v-if="imageList(item.proofUrls).length" class="evidence-group">
            <text>购物截图</text>
            <view class="thumbs">
              <image v-for="src in imageList(item.proofUrls)" :key="src" :src="src" mode="aspectFill" @tap="previewImages(imageList(item.proofUrls), src)" />
            </view>
          </view>
        </view>
        <view class="actions">
          <button class="ghost-btn" @tap="handleFeedback(item.id, 'supplement')">要求补充</button>
          <button class="ghost-btn" @tap="handleFeedback(item.id, 'rejected')">驳回</button>
          <button class="primary-btn" @tap="handleFeedback(item.id, 'approved')">通过</button>
        </view>
      </KzCard>
      <KzCard v-if="!dashboard.pendingFeedback.length" class="empty">暂无待审核反馈。</KzCard>
    </view>

    <view v-else-if="tab === 'recommend'" class="list">
      <KzCard v-for="item in dashboard.pendingRecommendations" :key="item.id" class="review">
        <view class="review-head">
          <view class="title-wrap">
            <text class="title">{{ item.name }}</text>
            <text class="meta">{{ item.teamName || '未绑定小队' }} · {{ memberName(item) }}</text>
          </view>
          <StatusTag :status="item.status" />
        </view>
        <view class="audit-details">
          <view class="detail-row">
            <text class="detail-label">分类</text>
            <text class="detail-value">{{ item.category || '未填写' }}</text>
          </view>
          <view class="detail-row">
            <text class="detail-label">渠道</text>
            <text class="detail-value">{{ item.channel || '未填写' }}</text>
          </view>
          <view class="detail-row">
            <text class="detail-label">参考价</text>
            <text class="detail-value">{{ item.referencePrice || '未填写' }}</text>
          </view>
          <view class="detail-row">
            <text class="detail-label">关系说明</text>
            <text class="detail-value">{{ item.relation || '未填写' }}</text>
          </view>
          <view class="detail-row">
            <text class="detail-label">推荐理由</text>
            <text class="detail-value">{{ item.reason || '未填写' }}</text>
          </view>
          <view v-if="item.reviewNote" class="detail-row">
            <text class="detail-label">审核备注</text>
            <text class="detail-value">{{ item.reviewNote }}</text>
          </view>
        </view>
        <view v-if="imageList(item.imageUrls).length" class="evidence">
          <view class="evidence-group">
            <text>产品图片</text>
            <view class="thumbs">
              <image v-for="src in imageList(item.imageUrls)" :key="src" :src="src" mode="aspectFill" @tap="previewImages(imageList(item.imageUrls), src)" />
            </view>
          </view>
        </view>
        <view class="actions">
          <button class="ghost-btn" @tap="handleRecommendation(item.id, 'supplement')">要求补充</button>
          <button class="ghost-btn" @tap="handleRecommendation(item.id, 'rejected')">驳回</button>
          <button class="primary-btn" @tap="handleRecommendation(item.id, 'approved')">通过</button>
        </view>
      </KzCard>
      <KzCard v-if="!dashboard.pendingRecommendations.length" class="empty">暂无待审核产品推荐。</KzCard>
    </view>

    <view v-else-if="tab === 'proof'" class="list">
      <KzCard v-for="item in dashboard.pendingProofUploads" :key="item.id" class="review">
        <view class="review-head">
          <view class="title-wrap">
            <text class="title">{{ item.productName || '实拍资料' }}</text>
            <text class="meta">{{ item.teamName || '未绑定小队' }} · {{ item.nickname || item.username || '成员' }}</text>
          </view>
          <StatusTag :status="item.status" />
        </view>
        <text class="desc">{{ proofKindText(item.kind) }} · {{ proofImageCount(item.imageUrls) }} 张图片</text>
        <text v-if="item.note" class="desc">备注：{{ item.note }}</text>
        <view v-if="imageList(item.imageUrls).length" class="evidence">
          <view class="evidence-group">
            <text>审核图片</text>
            <view class="thumbs">
              <image v-for="src in imageList(item.imageUrls)" :key="src" :src="src" mode="aspectFill" @tap="previewImages(imageList(item.imageUrls), src)" />
            </view>
          </view>
        </view>
        <view class="actions">
          <button class="ghost-btn" @tap="handleProofUpload(item.id, 'supplement')">要求补充</button>
          <button class="ghost-btn" @tap="handleProofUpload(item.id, 'rejected')">驳回</button>
          <button class="primary-btn" @tap="handleProofUpload(item.id, 'approved')">通过</button>
        </view>
      </KzCard>
      <KzCard v-if="!dashboard.pendingProofUploads.length" class="empty">暂无待审核实拍资料。</KzCard>
    </view>

    <view v-else-if="tab === 'souvenir'" class="list">
      <KzCard v-for="item in dashboard.pendingSouvenirClaims" :key="item.id" class="review souvenir-review">
        <view class="review-head">
          <view class="title-wrap">
            <text class="title">{{ item.souvenirName || '小队纪念品' }}</text>
            <text class="meta">{{ item.teamName }} · {{ item.nickname || item.username || '成员' }}</text>
          </view>
          <StatusTag :status="item.status" />
        </view>
        <view class="address-box">
          <text>{{ item.receiverName }} {{ item.receiverPhone }}</text>
          <text>{{ addressText(item) }}</text>
        </view>
        <view class="actions">
          <button class="ghost-btn" :disabled="item.status === 'rejected' || item.status === 'shipped'" @tap="handleSouvenirClaim(item.id, 'rejected')">驳回</button>
          <button class="ghost-btn" :disabled="item.status !== 'approved'" @tap="handleSouvenirClaim(item.id, 'shipped')">已发放</button>
          <button class="primary-btn" :disabled="item.status === 'approved' || item.status === 'shipped'" @tap="handleSouvenirClaim(item.id, 'approved')">通过</button>
        </view>
      </KzCard>
      <KzCard v-if="!dashboard.pendingSouvenirClaims.length" class="empty">暂无纪念品领取申请。</KzCard>
    </view>

    <view v-else-if="tab === 'photo'" class="list">
      <KzCard class="settings photo-management-card">
        <view class="photo-library-head">
          <view class="photo-library-copy">
            <text class="title">我的形象照</text>
            <text class="photo-desc">这里只管理你自己的形象照。开启融合形象照的证书，会优先使用主图。</text>
          </view>
          <button class="ghost-btn add-photo-btn" :disabled="uploadingCaptainPhoto" @tap="chooseCaptainPhoto()">
            {{ uploadingCaptainPhoto ? '上传中' : '添加形象照' }}
          </button>
        </view>
      </KzCard>

      <view v-if="captainPhotos.length" class="photo-grid">
        <KzCard v-for="photo in captainPhotos" :key="photo.id" class="photo-item-card">
          <image class="photo-item-image" :src="normalizeImageUrl(photo.photoUrl, '/static/mine/images/leader-xiaofeng.png')" mode="aspectFill" @tap="previewCaptainPhoto(photo.photoUrl)" />
          <view class="photo-item-copy">
            <view class="photo-title-row">
              <text>{{ isPrimaryPhoto(photo) ? '主形象照' : '形象照' }}</text>
              <text v-if="isPrimaryPhoto(photo)" class="primary-badge">证书默认</text>
            </view>
            <text class="photo-time">{{ formatPhotoTime(photo.createdAt) }}</text>
          </view>
          <view class="photo-actions-row">
            <button class="ghost-btn compact-btn" :disabled="isPrimaryPhoto(photo)" @tap="setPrimaryPhoto(photo)">设为主图</button>
            <button class="plain-btn compact-btn" @tap="previewCaptainPhoto(photo.photoUrl)">查看</button>
            <button class="danger-btn compact-btn" @tap="removeCaptainPhoto(photo)">删除</button>
          </view>
        </KzCard>
      </view>
    </view>

    <view v-else-if="tab === 'settings'" class="list">
      <KzCard class="settings">
        <text class="title">图片上传设置</text>
        <view class="field">
          <text>压缩质量（1-100，默认 50）</text>
          <input v-model="uploadQuality" class="field-input" type="number" />
        </view>
        <button class="primary-btn submit" @tap="saveUploadConfig()">保存上传设置</button>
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
            <text>对外展示产品（最多10）</text>
            <input v-model="settings[team.id].monthlyProductLimit" class="field-input" type="number" min="1" max="10" inputmode="numeric" />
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
  createCaptainPhoto,
  deleteCaptainPhoto,
  getCaptainDashboard,
  getCaptainPhotos,
  getUploadConfig,
  reviewFeedback,
  reviewProofUpload,
  reviewRecommendation,
  reviewSouvenirClaim,
  updateCaptainPhoto,
  updateUploadConfig,
  updateRewardSettings,
  updateTeamSettings,
  uploadImage,
  type CaptainDashboard,
  type CaptainPhoto,
  type CaptainSouvenirClaim,
  type ProofUpload
} from '../../api/dui'
import { ApiError } from '../../api/request'
import { normalizeImageUrl, requireLogin, toast } from '../../utils/nativeData'

const tab = ref<'feedback' | 'recommend' | 'proof' | 'souvenir' | 'photo' | 'settings'>('feedback')
const dashboard = reactive<CaptainDashboard>({
  teams: [],
  pendingFeedback: [],
  pendingRecommendations: [],
  pendingProofUploads: [],
  pendingSouvenirClaims: [],
  messages: []
})
const settings = reactive<Record<number, { slogan: string; bonusPool: string; monthlyProductLimit: string }>>({})
const captainPhotos = ref<CaptainPhoto[]>([])
const uploadQuality = ref('50')
const forbidden = ref(false)
const uploadingCaptainPhoto = ref(false)
const MONTHLY_PRODUCT_LIMIT_MIN = 1
const MONTHLY_PRODUCT_LIMIT_MAX = 10
const MONTHLY_PRODUCT_LIMIT_DEFAULT = 10

onLoad((query) => {
  if (query?.tab === 'recommend') tab.value = 'recommend'
  if (query?.tab === 'proof' || query?.tab === 'uploads') tab.value = 'proof'
  if (query?.tab === 'souvenir' || query?.tab === 'souvenirs') tab.value = 'souvenir'
  if (query?.tab === 'photo' || query?.tab === 'portrait' || query?.tab === 'captain-photo') tab.value = 'photo'
  if (query?.tab === 'settings' || query?.tab === 'rewards' || query?.tab === 'certificates') tab.value = 'settings'
})
onShow(load)

async function load() {
  try {
    forbidden.value = false
    const [data, photoRows] = await Promise.all([getCaptainDashboard(), getCaptainPhotos()])
    dashboard.teams = data.teams || []
    dashboard.pendingFeedback = data.pendingFeedback || []
    dashboard.pendingRecommendations = data.pendingRecommendations || []
    dashboard.pendingProofUploads = data.pendingProofUploads || []
    dashboard.pendingSouvenirClaims = data.pendingSouvenirClaims || []
    dashboard.messages = data.messages || []
    captainPhotos.value = sortCaptainPhotos(photoRows || [])
    const uploadConfig = await getUploadConfig()
    uploadQuality.value = String(uploadConfig.imageCompressionQuality || 50)
    for (const team of dashboard.teams) {
      settings[team.id] = {
        slogan: team.slogan || '',
        bonusPool: String(team.bonusPool || 0),
        monthlyProductLimit: String(normalizeMonthlyProductLimit(team.monthlyProductLimit || MONTHLY_PRODUCT_LIMIT_DEFAULT))
      }
    }
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin(`/pages/captain/index?tab=${tab.value}`)
    else if (error instanceof ApiError && error.statusCode === 403) {
      forbidden.value = true
      toast('没有权限操作该小队')
    }
    else toast('后台加载失败')
  }
}

async function handleFeedback(id: number, action: 'approved' | 'rejected' | 'supplement') {
  try {
    await reviewFeedback(id, action, action === 'supplement' ? '请补充实拍或购物截图' : '')
    toast('审核已更新')
    await load()
  } catch (error) {
    handleActionError(error, '审核失败')
  }
}

async function handleProofUpload(id: number, action: 'approved' | 'rejected' | 'supplement') {
  try {
    await reviewProofUpload(id, action, action === 'supplement' ? '请补充更清晰的实拍或购物截图' : '')
    toast('实拍审核已更新')
    await load()
  } catch (error) {
    handleActionError(error, '审核失败')
  }
}

async function handleRecommendation(id: number, action: 'approved' | 'rejected' | 'supplement') {
  try {
    await reviewRecommendation(id, action, action === 'supplement' ? '请补充产品图片或渠道信息' : '')
    toast('审核已更新')
    await load()
  } catch (error) {
    handleActionError(error, '审核失败')
  }
}

async function handleSouvenirClaim(id: number, action: 'approved' | 'rejected' | 'shipped') {
  try {
    await reviewSouvenirClaim(id, action)
    toast(action === 'shipped' ? '已标记发放' : '领取申请已更新')
    await load()
  } catch (error) {
    handleActionError(error, '处理失败')
  }
}

async function saveUploadConfig() {
  try {
    const imageCompressionQuality = Math.min(100, Math.max(1, Math.round(Number(uploadQuality.value || 50))))
    await updateUploadConfig({ imageCompressionQuality })
    uploadQuality.value = String(imageCompressionQuality)
    toast('上传设置已保存')
  } catch (error) {
    handleActionError(error, '保存失败')
  }
}

async function saveTeam(id: number) {
  try {
    const data = settings[id]
    const monthlyProductLimit = normalizeMonthlyProductLimit(data.monthlyProductLimit)
    settings[id].monthlyProductLimit = String(monthlyProductLimit)
    await updateTeamSettings(id, { slogan: data.slogan })
    await updateRewardSettings(id, {
      bonusPool: Number(data.bonusPool || 0),
      monthlyProductLimit
    })
    toast('配置已保存')
    await load()
  } catch (error) {
    handleActionError(error, '保存失败')
  }
}

function handleActionError(error: unknown, message: string) {
  if (error instanceof ApiError && error.statusCode === 401) requireLogin(`/pages/captain/index?tab=${tab.value}`)
  else if (error instanceof ApiError && error.statusCode === 403) toast('没有权限操作该小队')
  else if (error instanceof ApiError && error.message) toast(error.message)
  else toast(message)
}

function chooseCaptainPhoto() {
  if (uploadingCaptainPhoto.value) return
  uni.chooseImage({
    count: 1,
    sizeType: ['compressed'],
    sourceType: ['album', 'camera'],
    success: async (result) => {
      const filePath = result.tempFilePaths?.[0]
      if (!filePath) return
      uploadingCaptainPhoto.value = true
      try {
        const file = await uploadImage(filePath, { kind: 'captain-photo' })
        const photo = await createCaptainPhoto(file.url, captainPhotos.value.length === 0)
        captainPhotos.value = sortCaptainPhotos([photo, ...captainPhotos.value.filter(item => item.id !== photo.id)])
        toast('形象照已添加')
      } catch (error) {
        handleActionError(error, '上传失败')
      } finally {
        uploadingCaptainPhoto.value = false
      }
    }
  })
}

function isPrimaryPhoto(photo: CaptainPhoto) {
  return photo.isPrimary === true || Number(photo.isPrimary || 0) === 1
}

async function setPrimaryPhoto(photo: CaptainPhoto) {
  if (isPrimaryPhoto(photo)) return
  try {
    const updated = await updateCaptainPhoto(photo.id, { isPrimary: true })
    captainPhotos.value = sortCaptainPhotos(captainPhotos.value.map(item => ({ ...item, isPrimary: item.id === updated.id ? 1 : 0 })))
    toast('已设为主图')
  } catch (error) {
    handleActionError(error, '设置失败')
  }
}

async function removeCaptainPhoto(photo: CaptainPhoto) {
  try {
    await deleteCaptainPhoto(photo.id)
    captainPhotos.value = captainPhotos.value.filter(item => item.id !== photo.id)
    if (!captainPhotos.value.some(item => isPrimaryPhoto(item))) {
      const rows = await getCaptainPhotos()
      captainPhotos.value = sortCaptainPhotos(rows || [])
    }
    toast('已删除')
  } catch (error) {
    handleActionError(error, '删除失败')
  }
}

function previewCaptainPhoto(photoUrl?: string) {
  const photo = normalizeImageUrl(photoUrl || '')
  if (!photo) {
    toast('请先选择形象照')
    return
  }
  uni.previewImage({ urls: [photo], current: photo })
}

function sortCaptainPhotos(list: CaptainPhoto[]) {
  return [...list].sort((a, b) => Number(isPrimaryPhoto(b)) - Number(isPrimaryPhoto(a)) || Number(b.id) - Number(a.id))
}

function formatPhotoTime(value?: string) {
  if (!value) return '刚刚添加'
  const date = new Date(value)
  if (Number.isNaN(date.getTime())) return value
  const pad = (num: number) => String(num).padStart(2, '0')
  return `${date.getFullYear()}.${pad(date.getMonth() + 1)}.${pad(date.getDate())}`
}

function addressText(item: CaptainSouvenirClaim) {
  return [item.province, item.city, item.district, item.detail].filter(Boolean).join('')
}

function proofKindText(kind?: string) {
  if (kind === 'receipt') return '购物截图'
  if (kind === 'supplement') return '补充资料'
  return '产品实拍'
}

function proofImageCount(imageUrls?: ProofUpload['imageUrls']) {
  return imageList(imageUrls).length
}

function memberName(item: { nickname?: string; username?: string }) {
  return item.nickname || item.username || '成员'
}

function imageList(imageUrls?: string[] | string) {
  if (Array.isArray(imageUrls)) return imageUrls.map((item) => normalizeImageUrl(item)).filter(Boolean)
  if (typeof imageUrls === 'string' && imageUrls.trim()) {
    try {
      const parsed = JSON.parse(imageUrls)
      return Array.isArray(parsed) ? parsed.map((item) => normalizeImageUrl(item)).filter(Boolean) : []
    } catch {
      return imageUrls.split(',').map(item => normalizeImageUrl(item.trim())).filter(Boolean)
    }
  }
  return []
}

function normalizeMonthlyProductLimit(value?: string | number) {
  const parsed = Number(value || MONTHLY_PRODUCT_LIMIT_DEFAULT)
  if (!Number.isFinite(parsed)) return MONTHLY_PRODUCT_LIMIT_DEFAULT
  return Math.min(MONTHLY_PRODUCT_LIMIT_MAX, Math.max(MONTHLY_PRODUCT_LIMIT_MIN, Math.trunc(parsed)))
}

function previewImages(urls: string[], current: string) {
  const list = urls.filter(Boolean)
  if (!list.length) return
  uni.previewImage({
    urls: list,
    current
  })
}

function go(url: string) {
  if (url.startsWith('/pages/team/index')) uni.switchTab({ url: '/pages/team/index' })
  else uni.navigateTo({ url })
}
</script>

<style scoped>
.tabs-scroll { width: 100%; height: 84rpx; margin-bottom: 22rpx; white-space: nowrap; }
.tabs { display: inline-flex; min-width: 100%; gap: 8rpx; padding: 8rpx; border-radius: 999rpx; background: rgba(255,255,255,.8); border: 1rpx solid #f0ded6; box-sizing: border-box; }
.tabs button { flex: 0 0 auto; min-width: 136rpx; height: 66rpx; padding: 0 18rpx; border-radius: 999rpx; background: transparent; color: #73635c; font-size: 23rpx; font-weight: 800; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; display: flex; align-items: center; justify-content: center; line-height: 1; }
.tabs button.active { background: #fff0ef; border-color: #ffb5af; color: #ef4f52; }
.list { display: grid; gap: 16rpx; }
.permission-card { background: rgba(255,255,255,.95); }
.review { background: rgba(255,255,255,.95); }
.review-head { display: flex; justify-content: space-between; gap: 14rpx; align-items: center; }
.title-wrap { display: flex; flex-direction: column; gap: 6rpx; min-width: 0; flex: 1; }
.title { color: #321f18; font-size: 32rpx; font-weight: 950; line-height: 1.25; overflow-wrap: anywhere; }
.meta { color: #95857d; font-size: 24rpx; font-weight: 800; line-height: 1.35; overflow-wrap: anywhere; }
.desc { display: block; margin-top: 12rpx; color: #75675f; font-size: 26rpx; line-height: 1.5; }
.audit-details {
  display: grid;
  gap: 10rpx;
  margin-top: 16rpx;
  padding: 16rpx;
  border-radius: 18rpx;
  background: #fff8f5;
  border: 1rpx solid #f3dfd6;
}
.detail-row {
  display: grid;
  grid-template-columns: 128rpx minmax(0, 1fr);
  gap: 14rpx;
  align-items: start;
  font-size: 24rpx;
  line-height: 1.45;
}
.detail-label {
  color: #9b7d70;
  font-weight: 900;
  white-space: nowrap;
}
.detail-value {
  min-width: 0;
  color: #4f3c34;
  font-weight: 800;
  overflow-wrap: anywhere;
}
.evidence {
  display: grid;
  gap: 14rpx;
  margin-top: 16rpx;
}
.evidence-group {
  display: grid;
  gap: 10rpx;
}
.evidence-group > text {
  color: #8a7a72;
  font-size: 23rpx;
  font-weight: 900;
}
.thumbs {
  display: flex;
  gap: 12rpx;
  overflow-x: auto;
  padding-bottom: 4rpx;
}
.thumbs image {
  flex: 0 0 auto;
  width: 128rpx;
  height: 128rpx;
  border-radius: 14rpx;
  background: #f7eee9;
  border: 1rpx solid #f0ded6;
}
.actions { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 12rpx; margin-top: 20rpx; }
.actions button { min-width: 0; min-height: 64rpx; padding: 0 12rpx; font-size: 24rpx; white-space: nowrap; }
.actions button[disabled] { opacity: .48; }
.address-box { display: grid; gap: 8rpx; margin-top: 16rpx; padding: 18rpx; border-radius: 18rpx; background: #fff8f5; color: #5f4a41; font-size: 25rpx; line-height: 1.45; }
.empty { color: #75675f; font-size: 27rpx; }
.field { display: flex; flex-direction: column; gap: 10rpx; margin-top: 18rpx; color: #321f18; font-size: 26rpx; font-weight: 850; }
.grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14rpx; }
.submit { width: 100%; margin-top: 20rpx; }
.captain-photo-editor {
  display: flex;
  gap: 18rpx;
  align-items: center;
  margin-top: 18rpx;
  padding: 18rpx;
  border: 1rpx solid #f1ddd5;
  border-radius: 18rpx;
  background: #fff8f5;
}
.photo-management-card {
  background: rgba(255,255,255,.96);
}
.photo-library-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 18rpx;
}
.photo-library-copy {
  flex: 1;
  min-width: 0;
}
.photo-desc {
  display: block;
  margin-top: 12rpx;
  color: #75675f;
  font-size: 25rpx;
  line-height: 1.5;
}
.add-photo-btn {
  flex: 0 0 176rpx;
  width: 176rpx;
  height: 62rpx;
  margin: 0;
  padding: 0 14rpx;
  border-radius: 999rpx;
  color: #ef4f52;
  background: #fff0ef;
  font-size: 24rpx;
  font-weight: 900;
  display: flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
}
.photo-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14rpx;
}
.photo-item-card {
  min-width: 0;
  overflow: hidden;
  background: rgba(255,255,255,.96);
}
.photo-item-image {
  width: 100%;
  height: 240rpx;
  border-radius: 18rpx;
  background: #f7eee9;
  border: 1rpx solid #efd9cf;
  box-sizing: border-box;
}
.photo-item-copy {
  display: grid;
  gap: 6rpx;
  margin-top: 12rpx;
}
.photo-title-row {
  display: flex;
  align-items: center;
  gap: 8rpx;
  min-width: 0;
}
.photo-title-row > text:first-child {
  min-width: 0;
  color: #321f18;
  font-size: 27rpx;
  font-weight: 950;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.primary-badge {
  flex: 0 0 auto;
  height: 36rpx;
  padding: 0 10rpx;
  border-radius: 999rpx;
  background: #fff0ef;
  color: #ef4f52;
  font-size: 19rpx;
  font-weight: 900;
  display: flex;
  align-items: center;
}
.photo-time {
  color: #8a766f;
  font-size: 22rpx;
}
.photo-actions-row {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 8rpx;
  margin-top: 14rpx;
}
.photo-actions-row .compact-btn {
  width: 100%;
  min-width: 0;
  padding: 0 6rpx;
  font-size: 21rpx;
}
.photo-card-head {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 16rpx;
}
.captain-photo-editor.large {
  align-items: flex-start;
}
.captain-photo-editor.large .captain-photo-preview {
  flex-basis: 172rpx;
  width: 172rpx;
  height: 212rpx;
  border-radius: 22rpx;
}
.captain-photo-preview {
  flex: 0 0 132rpx;
  width: 132rpx;
  height: 132rpx;
  border-radius: 18rpx;
  border: 1rpx solid #efd9cf;
  background: #f7eee9;
}
.captain-photo-copy {
  flex: 1;
  min-width: 0;
  display: grid;
  gap: 8rpx;
}
.captain-photo-copy > text:first-child {
  color: #321f18;
  font-size: 27rpx;
  font-weight: 950;
}
.captain-photo-copy > text:nth-child(2) {
  color: #8a766f;
  font-size: 23rpx;
  line-height: 1.45;
}
.captain-photo-actions {
  display: flex;
  gap: 12rpx;
  align-items: center;
  margin-top: 4rpx;
}
.compact-btn {
  width: 156rpx;
  height: 56rpx;
  min-height: 56rpx;
  margin: 0;
  padding: 0 14rpx;
  border-radius: 999rpx;
  font-size: 23rpx;
  line-height: 56rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  white-space: nowrap;
}
</style>
