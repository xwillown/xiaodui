<template>
  <view class="edit-page">
    <KzHeader :title="productId ? '编辑产品' : '添加产品'" :subtitle="productId ? `正在编辑：${productName || '产品资料'}` : '填写产品资料并设置是否对外展示'" back />
    <view class="page-head">
      <button class="back-btn" @tap="goBack()">‹</button>
      <view class="page-head-copy">
        <text class="page-title">{{ productId ? '编辑产品' : '添加产品' }}</text>
        <text class="page-subtitle">{{ productId ? `正在编辑：${productName || '产品资料'}` : '填写产品资料并设置是否对外展示' }}</text>
      </view>
    </view>

    <view v-if="loading" class="panel loading-panel">
      <text>正在加载产品资料...</text>
    </view>

    <view v-else-if="forbidden" class="panel permission-panel">
      <text class="permission-title">暂无编辑权限</text>
      <text class="permission-desc">当前账号不能管理这个产品。</text>
      <button class="primary-btn submit" @tap="goBack()">返回后台</button>
    </view>

    <block v-else>
      <view class="panel import-panel">
        <view class="panel-head">
          <text>链接导入</text>
          <button class="plain-btn" :disabled="importing" @tap="readClipboard()">读取剪贴板</button>
        </view>
        <view class="field">
          <text>产品链接或口令</text>
          <textarea v-model="importSource" maxlength="1200" placeholder="粘贴抖音、淘宝、京东、小红书等复制来的产品网址或分享口令" />
        </view>
        <view class="import-actions">
          <button class="soft-btn" :disabled="importing || !importSource.trim()" @tap="importProduct()">{{ importing ? '识别中' : '自动识别导入' }}</button>
          <button v-if="importSource" class="plain-btn" @tap="clearImport()">清空</button>
        </view>
        <view v-if="preview" class="preview-card">
          <image v-if="preview.imageUrl" :src="preview.imageUrl" mode="aspectFill" />
          <view class="preview-copy">
            <text class="preview-title">{{ preview.name || '未识别到标题' }}</text>
            <text class="preview-sub">{{ preview.subtitle || preview.sourceUrl }}</text>
            <text v-if="preview.price" class="preview-price">参考价格 {{ preview.price }}</text>
          </view>
          <button class="primary-small" @tap="applyPreview()">应用</button>
        </view>
      </view>

      <view class="panel">
        <view class="panel-head">
          <text>基础资料</text>
          <button v-if="productId" class="plain-btn" @tap="load()">重新加载</button>
        </view>
        <view class="field">
          <text>产品名称</text>
          <input v-model="form.name" placeholder="例如：柏瑞美散粉" />
        </view>
        <view class="field">
          <text>品牌名称</text>
          <input v-model="form.brandName" placeholder="例如：PRAMY/柏瑞美" />
        </view>
        <view class="field">
          <text>品牌 Logo</text>
          <view class="logo-input-row">
            <input v-model="form.brandLogoUrl" placeholder="填写品牌 logo 图片地址" />
            <image v-if="form.brandLogoUrl" :src="form.brandLogoUrl" mode="aspectFit" />
          </view>
        </view>
        <view class="field">
          <text>商品链接</text>
          <input v-model="form.sourceUrl" placeholder="导入后会自动带入，也可以手动粘贴" />
        </view>
        <view class="field">
          <text>产品短说明</text>
          <input v-model="form.subtitle" placeholder="一句话说明产品亮点" />
        </view>
        <view class="field">
          <text>产品介绍</text>
          <textarea v-model="form.introduction" maxlength="2000" placeholder="录入产品卖点、适用人群、使用场景和注意事项" />
        </view>
        <view class="field">
          <text>图片地址</text>
          <input v-model="form.imageUrl" placeholder="可填 /static/... 或 https://..." />
        </view>
      </view>

      <view class="panel">
        <view class="panel-head">
          <text>展示设置</text>
        </view>
        <view class="form-grid">
          <view class="field">
            <text>奖金池</text>
            <input v-model="form.bonusPool" type="number" placeholder="5000" />
          </view>
          <view class="field">
            <text>绑定小队 ID</text>
            <input v-model="form.currentTeamId" type="number" placeholder="必填" />
          </view>
        </view>
        <view v-if="teams.length" class="team-picks">
          <button
            v-for="team in teams"
            :key="team.id"
            :class="{ active: Number(form.currentTeamId || 0) === Number(team.id) }"
            @tap="pickTeam(team.id)"
          >
            {{ team.name }}
          </button>
        </view>
        <view class="field">
          <text>产品状态</text>
          <view class="segmented">
            <button v-for="status in productStatuses" :key="status.value" :class="{ active: form.status === status.value }" @tap="selectStatus(status.value)">{{ status.label }}</button>
          </view>
        </view>
        <view class="field">
          <text>对外展示产品</text>
          <view class="segmented">
            <button :class="{ active: form.isFeatured }" @tap="setFeatured(true)">设为对外展示</button>
            <button :class="{ active: !form.isFeatured }" @tap="setFeatured(false)">不展示</button>
          </view>
          <text class="field-hint">对外展示需要绑定小队，并占用该小队本月最多 10 个展示名额。</text>
        </view>
      </view>

      <view class="panel">
        <view class="panel-head">
          <text>证书设置</text>
          <button class="plain-btn" @tap="openCertificatePreview()">预览证书</button>
        </view>
        <CertificatePreviewCard
          :product-name="form.name"
          :brand-name="form.brandName"
          :team-name="selectedTeamName"
          :style-value="form.certificateStyle"
          :avatar-enabled="form.certificateAvatarEnabled"
          :photo-url="selectedCertificatePhotoUrl"
          :logo-url="form.brandLogoUrl"
        />
        <view class="certificate-grid">
          <button
            v-for="style in certificateStyles"
            :key="style.value"
            :class="['certificate-style-btn', style.tone, { active: form.certificateStyle === style.value }]"
            @tap="selectCertificateStyle(style.value)"
          >
            <text>{{ style.label }}</text>
            <text>{{ style.subtitle }}</text>
          </button>
        </view>
        <view class="switch-row" @tap="toggleCertificateAvatar()">
          <view>
            <text>融合本人形象照</text>
            <text>开启后，证书会优先融合这里选择的队长形象照。</text>
          </view>
          <view :class="['switch', { active: form.certificateAvatarEnabled }]" />
        </view>
        <view v-if="form.certificateAvatarEnabled" class="field">
          <text>选择形象照</text>
          <view v-if="captainPhotos.length" class="certificate-photo-grid">
            <button
              v-for="photo in captainPhotos"
              :key="photo.id"
              :class="['certificate-photo-pick', { active: Number(form.certificateCaptainPhotoId || 0) === Number(photo.id) }]"
              @tap="selectCertificateCaptainPhoto(photo.id)"
            >
              <image :src="normalizeImageUrl(photo.photoUrl, '/static/mine/images/leader-xiaofeng.png')" mode="aspectFill" />
              <text>{{ isPrimaryPhoto(photo) ? '主图' : '形象照' }}</text>
            </button>
          </view>
          <view v-else class="empty-photo-hint">
            <text>还没有形象照，请先到“我的 - 形象照”添加。</text>
          </view>
          <text class="field-hint">不选择时会默认使用你的主形象照。</text>
        </view>
      </view>

      <view class="sticky-actions">
        <button class="ghost-btn" @tap="goBack()">取消</button>
        <button class="primary-btn" :disabled="saving" @tap="save()">{{ saving ? '保存中' : '保存产品' }}</button>
      </view>

      <view v-if="certificatePreviewVisible" class="preview-mask" @tap="closeCertificatePreview()">
        <view class="preview-dialog" @tap.stop>
          <view class="preview-dialog-head">
            <text>证书预览</text>
            <button class="plain-btn close-preview" @tap="closeCertificatePreview()">关闭</button>
          </view>
          <CertificatePreviewCard
            large
            :product-name="form.name"
            :brand-name="form.brandName"
            :team-name="selectedTeamName"
            :style-value="form.certificateStyle"
            :avatar-enabled="form.certificateAvatarEnabled"
            :photo-url="selectedCertificatePhotoUrl"
            :logo-url="form.brandLogoUrl"
          />
        </view>
      </view>
    </block>
  </view>
</template>

<script setup lang="ts">
import { computed, reactive, ref } from 'vue'
import { onLoad } from '@dcloudio/uni-app'
import CertificatePreviewCard from '../../components/CertificatePreviewCard.vue'
import KzHeader from '../../components/KzHeader.vue'
import {
  createAdminProduct,
  getCaptainPhotos,
  getAdminProducts,
  getAdminTeams,
  previewAdminProduct,
  updateAdminProduct,
  type AdminTeam,
  type CaptainPhoto,
  type Product,
  type ProductPreview
} from '../../api/dui'
import { ApiError, getCachedUser } from '../../api/request'
import { certificateStyles } from '../../utils/certificateStyles'
import { normalizeImageUrl, requireLogin, toast } from '../../utils/nativeData'

const productId = ref(0)
const productName = ref('')
const products = ref<Product[]>([])
const teams = ref<AdminTeam[]>([])
const captainPhotos = ref<CaptainPhoto[]>([])
const loading = ref(true)
const saving = ref(false)
const importing = ref(false)
const forbidden = ref(false)
const certificatePreviewVisible = ref(false)
const importSource = ref('')
const preview = ref<ProductPreview | null>(null)
const cachedUser = getCachedUser<{ role?: string }>()
const canManageSystem = cachedUser?.role === 'admin'
const canManageTeam = cachedUser?.role === 'captain' || canManageSystem

const productStatuses = [
  { label: '收集', value: 'collecting' },
  { label: '投价', value: 'price_voting' },
  { label: '预告', value: 'live_preview' },
  { label: '进行中', value: 'active' },
  { label: '结束', value: 'ended' },
  { label: '停用', value: 'disabled' }
]

const form = reactive({
  name: '',
  subtitle: '',
  brandName: '',
  brandLogoUrl: '',
  introduction: '',
  sourceUrl: '',
  certificateStyle: 'gold-classic',
  certificateAvatarEnabled: false,
  certificateCaptainPhotoId: '',
  imageUrl: '',
  status: 'collecting',
  bonusPool: '5000',
  currentTeamId: '',
  isFeatured: false
})

const captainTeamIds = computed(() => {
  if (canManageSystem) return [] as number[]
  return teams.value.map((item) => Number(item.id)).filter((id) => Number.isFinite(id) && id > 0)
})
const selectedTeamName = computed(() => {
  const team = teams.value.find((item) => Number(item.id) === Number(form.currentTeamId || 0))
  return team?.name || '看中小队'
})
const selectedCertificatePhotoUrl = computed(() => {
  if (!form.certificateAvatarEnabled) return ''
  const selectedId = Number(form.certificateCaptainPhotoId || 0)
  const selectedPhoto = captainPhotos.value.find((item) => Number(item.id) === selectedId)
  const primaryPhoto = captainPhotos.value.find((item) => isPrimaryPhoto(item))
  return selectedPhoto?.photoUrl || primaryPhoto?.photoUrl || ''
})

onLoad((options) => {
  productId.value = Number(options?.id || 0)
  if (options?.teamId) form.currentTeamId = String(options.teamId)
  load()
})

async function load() {
  loading.value = true
  try {
    forbidden.value = false
    const [teamRows, productRows, photoRows] = await Promise.all([getAdminTeams(), getAdminProducts(), getCaptainPhotos()])
    teams.value = teamRows || []
    products.value = productRows || []
    captainPhotos.value = sortCaptainPhotos(photoRows || [])
    if (!canManageSystem && !form.currentTeamId && teams.value.length === 1) {
      form.currentTeamId = String(teams.value[0]?.id || '')
    }
    if (productId.value) {
      const product = products.value.find((item) => Number(item.id) === Number(productId.value))
      if (!product) {
        forbidden.value = true
        toast('产品不存在，请返回刷新后重试')
        return
      }
      fillForm(product)
    }
  } catch (error) {
    handleError(error, '产品资料加载失败')
  } finally {
    loading.value = false
  }
}

function fillForm(product: Product) {
  productName.value = product.name || ''
  form.name = product.name || ''
  form.subtitle = product.subtitle || ''
  form.brandName = product.brandName || ''
  form.brandLogoUrl = product.brandLogoUrl || ''
  form.introduction = product.introduction || ''
  form.sourceUrl = product.sourceUrl || ''
  form.certificateStyle = product.certificateStyle || 'gold-classic'
  form.certificateAvatarEnabled = Number(product.certificateAvatarEnabled || 0) === 1 || product.certificateAvatarEnabled === true
  form.certificateCaptainPhotoId = product.certificateCaptainPhotoId ? String(product.certificateCaptainPhotoId) : ''
  form.imageUrl = product.imageUrl || ''
  form.status = product.status || 'collecting'
  form.bonusPool = String(product.bonusPool || 0)
  form.currentTeamId = product.currentTeamId ? String(product.currentTeamId) : ''
  form.isFeatured = isProductFeatured(product)
}

function parseTeamId(rawTeamId: string | number | undefined) {
  const teamId = Number(rawTeamId || 0)
  if (!Number.isFinite(teamId)) return 0
  return Math.max(0, Math.trunc(teamId))
}

function isProductFeatured(product: Product) {
  const value = product.isFeatured
  if (value === undefined) return true
  return Number(value) === 1 || value === true
}

function isShownProduct(product: Product) {
  return product.status === 'active' && isProductFeatured(product)
}

function canManageCaptainTeam(teamId: number) {
  if (canManageSystem || !teamId) return true
  return captainTeamIds.value.includes(teamId)
}

function monthlyShownCount(teamId: number) {
  return products.value.filter((product) => {
    if (Number(product.id) === Number(productId.value)) return false
    return parseTeamId(product.currentTeamId) === teamId && isShownProduct(product)
  }).length
}

function pickTeam(teamId: number) {
  form.currentTeamId = String(teamId)
}

function selectStatus(status: string) {
  form.status = status
  if (status !== 'active') form.isFeatured = false
}

function setFeatured(value: boolean) {
  form.isFeatured = value
  if (value) form.status = 'active'
}

function selectCertificateStyle(style: string) {
  form.certificateStyle = style
}

function toggleCertificateAvatar() {
  form.certificateAvatarEnabled = !form.certificateAvatarEnabled
}

function selectCertificateCaptainPhoto(photoId: number) {
  form.certificateCaptainPhotoId = String(photoId)
}

function openCertificatePreview() {
  certificatePreviewVisible.value = true
}

function closeCertificatePreview() {
  certificatePreviewVisible.value = false
}

function isPrimaryPhoto(photo: CaptainPhoto) {
  return photo.isPrimary === true || Number(photo.isPrimary || 0) === 1
}

function sortCaptainPhotos(list: CaptainPhoto[]) {
  return [...list].sort((a, b) => Number(isPrimaryPhoto(b)) - Number(isPrimaryPhoto(a)) || Number(b.id) - Number(a.id))
}

function readClipboard() {
  uni.getClipboardData({
    success: (result) => {
      const value = String(result.data || '').trim()
      if (!value) {
        toast('剪贴板没有可用内容')
        return
      }
      importSource.value = value
      importProduct()
    },
    fail: () => toast('读取剪贴板失败，请手动粘贴')
  })
}

function clearImport() {
  importSource.value = ''
  preview.value = null
}

async function importProduct() {
  const source = importSource.value.trim()
  if (!source) {
    toast('请先粘贴产品链接')
    return
  }
  importing.value = true
  try {
    preview.value = await previewAdminProduct(source)
    if (!preview.value?.name && !preview.value?.imageUrl) {
      toast('识别结果较少，请检查链接')
      return
    }
    toast('已识别产品信息')
    if (!form.name.trim() && preview.value.name) applyPreview()
  } catch (error) {
    handleError(error, '产品链接识别失败')
  } finally {
    importing.value = false
  }
}

function applyPreview() {
  if (!preview.value) return
  if (preview.value.name) form.name = preview.value.name
  if (preview.value.subtitle) form.subtitle = preview.value.subtitle
  if (preview.value.brandName) form.brandName = preview.value.brandName
  if (preview.value.brandLogoUrl) form.brandLogoUrl = preview.value.brandLogoUrl
  if (preview.value.introduction) form.introduction = preview.value.introduction
  if (preview.value.sourceUrl) form.sourceUrl = preview.value.sourceUrl
  if (preview.value.imageUrl) form.imageUrl = preview.value.imageUrl
  toast('已应用到产品表单')
}

async function save() {
  if (!canManageTeam) {
    toast('暂无产品管理权限')
    return
  }
  if (!form.name.trim()) {
    toast('请输入产品名称')
    return
  }
  const teamId = parseTeamId(form.currentTeamId)
  if (!teamId && (form.isFeatured || form.status === 'active')) {
    toast('对外展示产品请先绑定小队')
    return
  }
  if (teamId && !canManageCaptainTeam(teamId)) {
    toast('该队伍不在你的管理范围')
    return
  }
  if (teamId && form.isFeatured && form.status === 'active' && monthlyShownCount(teamId) >= 10) {
    toast('该小队对外展示已达上限（10个）')
    return
  }

  saving.value = true
  try {
    const payload = {
      name: form.name.trim(),
      subtitle: form.subtitle.trim(),
      brandName: form.brandName.trim(),
      brandLogoUrl: form.brandLogoUrl.trim(),
      introduction: form.introduction.trim(),
      sourceUrl: form.sourceUrl.trim(),
      certificateStyle: form.certificateStyle,
      certificateAvatarEnabled: form.certificateAvatarEnabled,
      certificateCaptainPhotoId: form.certificateAvatarEnabled ? Number(form.certificateCaptainPhotoId || 0) || undefined : undefined,
      imageUrl: form.imageUrl.trim(),
      status: form.status,
      bonusPool: Number(form.bonusPool || 0),
      currentTeamId: teamId || undefined,
      isFeatured: form.isFeatured
    }
    if (productId.value) await updateAdminProduct(productId.value, payload)
    else await createAdminProduct(payload)
    toast(productId.value ? '产品已更新' : '产品已添加')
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
  if (error instanceof ApiError && error.statusCode === 401) requireLogin(`/pages/admin-product-edit/index${productId.value ? `?id=${productId.value}` : ''}`)
  else if (error instanceof ApiError && error.statusCode === 403) {
    forbidden.value = true
    toast('暂无编辑权限')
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

.panel {
  margin-bottom: 22rpx;
  padding: 22rpx;
  border: 1rpx solid #f0ded6;
  border-radius: 20rpx;
  background: rgba(255, 255, 255, .94);
  box-shadow: 0 12rpx 32rpx rgba(112, 54, 30, .06);
}

.page-head {
  display: flex;
  align-items: center;
  gap: 18rpx;
  margin-bottom: 24rpx;
}

.back-btn {
  width: 64rpx;
  height: 64rpx;
  border-radius: 50%;
  background: #fff;
  color: #321a12;
  font-size: 48rpx;
  line-height: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 8rpx 18rpx rgba(86, 45, 31, .08);
}

.page-head-copy {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 6rpx;
}

.page-title {
  color: #321a12;
  font-size: 38rpx;
  font-weight: 950;
  line-height: 1.15;
}

.page-subtitle {
  color: #7e6d65;
  font-size: 25rpx;
  line-height: 1.35;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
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

.field input {
  height: 72rpx;
  padding: 0 20rpx;
  border: 1rpx solid #eadbd2;
  border-radius: 16rpx;
  background: #fff;
  color: #321a12;
  font-size: 26rpx;
  box-sizing: border-box;
}

.field textarea {
  width: 100%;
  min-height: 132rpx;
  padding: 18rpx 20rpx;
  border: 1rpx solid #eadbd2;
  border-radius: 16rpx;
  background: #fff;
  color: #321a12;
  font-size: 26rpx;
  line-height: 1.45;
  box-sizing: border-box;
}

.logo-input-row {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 82rpx;
  gap: 12rpx;
  align-items: center;
}

.logo-input-row image {
  width: 82rpx;
  height: 82rpx;
  border: 1rpx solid #eadbd2;
  border-radius: 16rpx;
  background: #fff8f5;
}

.field-hint {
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

.team-picks,
.segmented {
  display: flex;
  flex-wrap: wrap;
  gap: 10rpx;
}

.import-actions {
  display: flex;
  gap: 12rpx;
  margin-top: 18rpx;
}

.preview-card {
  margin-top: 18rpx;
  padding: 16rpx;
  border: 1rpx solid #f0ded6;
  border-radius: 18rpx;
  background: #fff9f6;
  display: grid;
  grid-template-columns: 112rpx minmax(0, 1fr) 118rpx;
  gap: 16rpx;
  align-items: center;
}

.preview-card image {
  width: 112rpx;
  height: 112rpx;
  border-radius: 16rpx;
  background: #fff0ef;
}

.preview-copy {
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 8rpx;
}

.preview-title,
.preview-sub,
.preview-price {
  min-width: 0;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.preview-title {
  color: #321a12;
  font-size: 28rpx;
  font-weight: 950;
}

.preview-sub {
  color: #786962;
  font-size: 23rpx;
}

.preview-price {
  color: #ef4f52;
  font-size: 23rpx;
  font-weight: 850;
}

.team-picks {
  margin-top: 16rpx;
}

.certificate-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12rpx;
  margin-top: 16rpx;
}

.certificate-style-btn {
  min-width: 0;
  min-height: 116rpx;
  padding: 16rpx;
  border: 2rpx solid transparent;
  border-radius: 16rpx;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  justify-content: center;
  gap: 8rpx;
  text-align: left;
  box-sizing: border-box;
}

.certificate-style-btn text:first-child {
  color: #2b1a12;
  font-size: 25rpx;
  font-weight: 950;
}

.certificate-style-btn text:last-child {
  color: rgba(55, 43, 35, .72);
  font-size: 20rpx;
  line-height: 1.25;
}

.certificate-style-btn.active {
  border-color: #ef4f52;
  box-shadow: 0 10rpx 22rpx rgba(239, 79, 82, .12);
}

.switch-row {
  margin-top: 18rpx;
  padding: 18rpx;
  border: 1rpx solid #f0ded6;
  border-radius: 18rpx;
  background: #fff9f6;
  display: grid;
  grid-template-columns: minmax(0, 1fr) 86rpx;
  gap: 18rpx;
  align-items: center;
}

.switch-row > view:first-child {
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 8rpx;
}

.switch-row > view:first-child text:first-child {
  color: #321a12;
  font-size: 26rpx;
  font-weight: 950;
}

.switch-row > view:first-child text:last-child {
  color: #8c7b72;
  font-size: 22rpx;
  line-height: 1.35;
  font-weight: 500;
}

.certificate-photo-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12rpx;
}

.certificate-photo-pick {
  min-width: 0;
  height: 178rpx;
  padding: 10rpx;
  border: 2rpx solid #f0ded6;
  border-radius: 18rpx;
  background: #fffaf7;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 8rpx;
  box-sizing: border-box;
}

.certificate-photo-pick image {
  width: 92rpx;
  height: 92rpx;
  border-radius: 16rpx;
  background: #f7eee9;
}

.certificate-photo-pick text {
  max-width: 100%;
  color: #7b675e;
  font-size: 21rpx;
  font-weight: 850;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.certificate-photo-pick.active {
  border-color: #ef4f52;
  background: #fff0ef;
  box-shadow: 0 10rpx 22rpx rgba(239, 79, 82, .12);
}

.certificate-photo-pick.active text {
  color: #ef4f52;
}

.preview-mask {
  position: fixed;
  inset: 0;
  z-index: 1000;
  padding: 42rpx 24rpx calc(42rpx + env(safe-area-inset-bottom));
  background: rgba(44, 25, 16, .46);
  display: flex;
  align-items: center;
  justify-content: center;
  box-sizing: border-box;
}

.preview-dialog {
  width: 100%;
  max-height: 88vh;
  padding: 24rpx;
  border-radius: 28rpx;
  background: #fffdfb;
  box-shadow: 0 28rpx 72rpx rgba(38, 19, 10, .24);
  box-sizing: border-box;
}

.preview-dialog-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16rpx;
  margin-bottom: 18rpx;
}

.preview-dialog-head text {
  color: #321a12;
  font-size: 32rpx;
  font-weight: 950;
}

.close-preview {
  width: 112rpx;
  min-width: 112rpx;
}

.empty-photo-hint {
  min-height: 86rpx;
  padding: 18rpx;
  border: 1rpx dashed #eadbd2;
  border-radius: 16rpx;
  background: #fffaf7;
  color: #8c7b72;
  font-size: 24rpx;
  line-height: 1.4;
  box-sizing: border-box;
}

.switch {
  position: relative;
  width: 82rpx;
  height: 46rpx;
  border-radius: 999rpx;
  background: #e7d8d0;
  transition: background .2s ease;
}

.switch::after {
  content: "";
  position: absolute;
  top: 5rpx;
  left: 5rpx;
  width: 36rpx;
  height: 36rpx;
  border-radius: 50%;
  background: #fff;
  box-shadow: 0 4rpx 10rpx rgba(80, 45, 30, .18);
  transition: transform .2s ease;
}

.switch.active {
  background: #ef4f52;
}

.switch.active::after {
  transform: translateX(36rpx);
}

.cert-gold-classic { background: linear-gradient(135deg, #fffaf0, #fffdf8 52%, #f4ead4); }
.cert-rose-warm { background: linear-gradient(135deg, #fff1f2, #fff9f7 55%, #ffe3df); }
.cert-jade-fresh { background: linear-gradient(135deg, #edf9f2, #fffdfa 55%, #dff3e8); }
.cert-blue-trust { background: linear-gradient(135deg, #edf4ff, #fbfdff 55%, #dbe9ff); }
.cert-purple-dream { background: linear-gradient(135deg, #f5efff, #fffafd 55%, #eadfff); }
.cert-red-honor { background: linear-gradient(135deg, #fff0ed, #fff8f2 55%, #ffd9cf); }
.cert-cream-elegant { background: linear-gradient(135deg, #fff9ea, #fffffb 55%, #f4eadb); }
.cert-black-gold { background: linear-gradient(135deg, #221811, #443020 58%, #f4dfac); }
.cert-black-gold text,
.cert-black-gold .cert-title,
.cert-black-gold .cert-name,
.cert-black-gold .cert-desc,
.cert-black-gold .cert-en { color: #fff4d2 !important; }
.cert-green-nature { background: linear-gradient(135deg, #effbea, #fffef6 55%, #d9efcf); }
.cert-silver-modern { background: linear-gradient(135deg, #f3f6f9, #ffffff 55%, #dfe6ee); }

.team-picks button,
.segmented button {
  min-width: 104rpx;
  height: 56rpx;
  padding: 0 16rpx;
  border-radius: 999rpx;
  background: #fff8f5;
  border: 1rpx solid #f0ded6;
  color: #725f57;
  font-size: 23rpx;
  font-weight: 850;
  display: flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
}

.team-picks button.active,
.segmented button.active {
  border-color: #ffb5af;
  background: #fff0ef;
  color: #ef4f52;
}

.plain-btn,
.ghost-btn,
.primary-btn,
.soft-btn,
.primary-small {
  margin: 0;
  border: 0;
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
}

.soft-btn {
  flex: 1;
  min-width: 0;
  height: 64rpx;
  border-radius: 999rpx;
  background: #fff0ef;
  color: #ef4f52;
  font-size: 25rpx;
  font-weight: 900;
}

.primary-small {
  min-width: 0;
  height: 58rpx;
  border-radius: 999rpx;
  background: #ef4f52;
  color: #fff;
  font-size: 24rpx;
  font-weight: 900;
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

.sticky-actions {
  position: sticky;
  bottom: calc(18rpx + env(safe-area-inset-bottom));
  display: grid;
  grid-template-columns: 220rpx minmax(0, 1fr);
  gap: 14rpx;
  padding-top: 10rpx;
}

.ghost-btn,
.primary-btn {
  height: 82rpx;
  border-radius: 999rpx;
  font-size: 28rpx;
  font-weight: 950;
}

.ghost-btn {
  background: #fff7f3;
  color: #9b6a50;
}

.primary-btn {
  background: linear-gradient(135deg, #ff6862, #ef4f52);
  color: #fff;
  box-shadow: 0 16rpx 28rpx rgba(239, 79, 82, .18);
}
</style>
