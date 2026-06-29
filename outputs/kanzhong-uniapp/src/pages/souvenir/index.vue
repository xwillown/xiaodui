<template>
  <view class="plain-page">
    <KzHeader title="纪念品领取" subtitle="完成真实反馈后领取小队专属礼遇" back />
    <view v-if="souvenir" class="card hero">
      <image class="photo" src="/static/legacy/souvenir-claim-assets/images/souvenir-hero-art.png" mode="aspectFill" />
      <view class="copy">
        <text class="kicker">本月小队纪念品</text>
        <text class="title">{{ souvenir.name }}</text>
        <text class="desc">{{ souvenir.description }}</text>
        <text class="quota">剩余名额 {{ souvenir.quotaLeft }}/{{ souvenir.quotaTotal }}</text>
      </view>
    </view>
    <KzCard class="steps">
      <view v-for="step in requirements" :key="step.key" class="step" :class="{ pending: !step.met }">
        <text class="check">{{ step.met ? '✓' : '!' }}</text>
        <view class="step-copy">
          <text>{{ step.label }}</text>
          <button v-if="!step.met && step.actionText" class="step-action" @tap="goStep(step.actionUrl)">{{ step.actionText }}</button>
        </view>
      </view>
    </KzCard>
    <KzCard class="form">
      <view class="form-head">
        <text class="label">收货地址</text>
        <text v-if="defaultAddress" class="address-badge">默认地址</text>
      </view>
      <view v-if="defaultAddress && !editingAddress" class="address-card">
        <view class="address-line">
          <text class="receiver">{{ defaultAddress.receiverName }}</text>
          <text>{{ defaultAddress.phone }}</text>
        </view>
        <text class="address-detail">{{ addressText }}</text>
        <button class="ghost-btn edit-address" @tap="startEditAddress()">修改地址</button>
      </view>
      <view v-else class="address-form">
        <input v-model="addressForm.receiverName" class="field-input" placeholder="收件人姓名" />
        <input v-model="addressForm.phone" class="field-input" type="number" maxlength="11" placeholder="收件人手机号" />
        <input v-model="addressForm.region" class="field-input" placeholder="省市区，例如：广东省 深圳市 南山区" />
        <textarea v-model="addressForm.detail" class="field-textarea" maxlength="120" placeholder="详细地址，门牌号等" />
        <view class="address-actions">
          <button v-if="editingAddress" class="ghost-btn cancel-address" @tap="cancelEditAddress()">取消</button>
          <button class="ghost-btn save-address" :disabled="savingAddress" @tap="saveAddress()">{{ savingAddress ? '保存中' : editingAddress ? '保存修改' : '保存收货地址' }}</button>
        </view>
      </view>
      <text v-if="claimStatus" class="claim-status">你已提交领取申请，当前状态：{{ claimStatusText }}</text>
      <button class="primary-btn submit" :class="{ disabled: submitDisabled }" :disabled="submitDisabled" @tap="claim()">{{ submitText }}</button>
    </KzCard>
  </view>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import KzCard from '../../components/KzCard.vue'
import KzHeader from '../../components/KzHeader.vue'
import { createAddress, getSouvenirCurrent, getSouvenirEligibility, submitSouvenirClaim, updateAddress, type Address, type SouvenirClaim, type SouvenirRequirement } from '../../api/dui'
import { ApiError } from '../../api/request'
import { requireLogin, toast } from '../../utils/nativeData'

const souvenir = ref<SouvenirClaim | null>(null)
const addressId = ref('')
const defaultAddress = ref<Address | null>(null)
const addressForm = ref({
  receiverName: '',
  phone: '',
  region: '',
  detail: ''
})
const requirements = ref<SouvenirRequirement[]>([])
const claimStatus = ref('')
const submitting = ref(false)
const savingAddress = ref(false)
const editingAddress = ref(false)
onShow(load)

const addressText = computed(() => {
  if (!defaultAddress.value) return ''
  return [defaultAddress.value.province, defaultAddress.value.city, defaultAddress.value.district, defaultAddress.value.detail]
    .filter(Boolean)
    .join(' ')
})

const claimStatusText = computed(() => {
  if (claimStatus.value === 'submitted') return '待队长审核'
  if (claimStatus.value === 'approved') return '已通过，等待发放'
  if (claimStatus.value === 'shipped') return '已发放'
  if (claimStatus.value === 'rejected') return '未通过'
  return claimStatus.value
})

const hasActiveClaim = computed(() => ['submitted', 'approved', 'shipped'].includes(claimStatus.value))
const submitDisabled = computed(() => submitting.value || hasActiveClaim.value)
const submitText = computed(() => {
  if (submitting.value) return '提交中'
  if (claimStatus.value === 'submitted') return '已提交申请'
  if (claimStatus.value === 'approved') return '申请已通过'
  if (claimStatus.value === 'shipped') return '已发放'
  return '提交领取申请'
})

async function load() {
  try {
    const eligibility = await getSouvenirEligibility()
    souvenir.value = eligibility.souvenir
    requirements.value = eligibility.requirements || []
    claimStatus.value = eligibility.claim?.status || ''
    defaultAddress.value = eligibility.defaultAddress || null
    addressId.value = eligibility.defaultAddressId ? String(eligibility.defaultAddressId) : ''
    if (!editingAddress.value && !defaultAddress.value) clearAddressForm()
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) {
      souvenir.value = await getSouvenirCurrent()
      requirements.value = [
        { key: 'login', label: '登录后查看真实领取资格', met: false, actionText: '去登录', actionUrl: '/pages/login/index?redirect=%2Fpages%2Fsouvenir%2Findex' }
      ]
      return
    }
    toast('领取资格加载失败')
  }
}

async function saveAddress() {
  const receiverName = addressForm.value.receiverName.trim()
  const phone = addressForm.value.phone.trim()
  const detail = addressForm.value.detail.trim()
  if (!receiverName) return toast('请填写收件人')
  if (!/^1\d{10}$/.test(phone)) return toast('请填写正确手机号')
  if (!detail) return toast('请填写详细地址')

  const regionParts = addressForm.value.region.trim().split(/\s+/).filter(Boolean)
  savingAddress.value = true
  try {
    const payload = {
      receiverName,
      phone,
      province: regionParts[0] || '',
      city: regionParts[1] || '',
      district: regionParts.slice(2).join(' ') || '',
      detail,
      label: '家',
      isDefault: true
    }
    if (editingAddress.value && defaultAddress.value?.id) {
      await updateAddress(defaultAddress.value.id, payload)
      toast('地址已更新')
    } else {
      await createAddress(payload)
      toast('地址已保存')
    }
    editingAddress.value = false
    clearAddressForm()
    await load()
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin('/pages/souvenir/index')
    else toast(error instanceof ApiError ? error.message : '地址保存失败')
  } finally {
    savingAddress.value = false
  }
}

function startEditAddress() {
  if (!defaultAddress.value) return
  editingAddress.value = true
  addressForm.value = {
    receiverName: defaultAddress.value.receiverName || '',
    phone: defaultAddress.value.phone || '',
    region: [defaultAddress.value.province, defaultAddress.value.city, defaultAddress.value.district].filter(Boolean).join(' '),
    detail: defaultAddress.value.detail || ''
  }
}

function cancelEditAddress() {
  editingAddress.value = false
  clearAddressForm()
}

function clearAddressForm() {
  addressForm.value = {
    receiverName: '',
    phone: '',
    region: '',
    detail: ''
  }
}

async function claim() {
  if (!souvenir.value) return toast('暂无可领取纪念品')
  if (hasActiveClaim.value) return toast(`当前状态：${claimStatusText.value}`)
  const unmet = requirements.value.filter((item) => !item.met)
  if (unmet.length) {
    showUnmetRequirements()
    return
  }
  submitting.value = true
  try {
    await submitSouvenirClaim({ souvenirId: souvenir.value.id, addressId: addressId.value ? Number(addressId.value) : undefined })
    uni.redirectTo({ url: '/pages/native-page/index?key=souvenir-apply-success' })
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin()
    else if (error instanceof ApiError && ['SOUVENIR_NOT_ELIGIBLE', 'SOUVENIR_ALREADY_CLAIMED'].includes(error.code)) {
      const data = error.data as { requirements?: SouvenirRequirement[]; defaultAddressId?: number | null; defaultAddress?: Address | null; claim?: { status: string } | null } | undefined
      if (data?.requirements) requirements.value = data.requirements
      if (data?.defaultAddress) defaultAddress.value = data.defaultAddress
      addressId.value = data?.defaultAddressId ? String(data.defaultAddressId) : addressId.value
      claimStatus.value = data?.claim?.status || claimStatus.value
      if (error.code === 'SOUVENIR_ALREADY_CLAIMED') toast('你已提交过领取申请')
      else showUnmetRequirements()
    } else toast(error instanceof ApiError ? error.message : '申请失败')
  } finally {
    submitting.value = false
  }
}

function showUnmetRequirements() {
  const unmet = requirements.value.filter((item) => !item.met)
  if (!unmet.length) return toast('还不符合领取条件')
  const first = unmet[0]
  uni.showModal({
    title: '暂不符合领取条件',
    content: `还需要：${unmet.map((item) => item.label).join('、')}`,
    confirmText: first.actionText || '去完成',
    cancelText: '知道了',
    success: (res) => {
      if (res.confirm) goStep(first.actionUrl)
    }
  })
}

function goStep(url?: string) {
  if (!url) return
  if (url.startsWith('/pages/souvenir/index')) {
    toast('请在下方填写收货地址')
    return
  }
  if (url.startsWith('/pages/home/index') || url.startsWith('/pages/team/index') || url.startsWith('/pages/product/index') || url.startsWith('/pages/mine/index')) {
    uni.switchTab({ url: url.split('?')[0] })
    return
  }
  uni.navigateTo({ url })
}
</script>

<style scoped>
.card {
  border: 1rpx solid #f0ded6;
  border-radius: 20rpx;
  background: rgba(255, 255, 255, 0.9);
  box-shadow: 0 16rpx 42rpx rgba(98, 48, 28, 0.08);
  overflow: hidden;
  padding: 24rpx;
}

.hero {
  min-height: 260rpx;
  width: 100%;
  display: flex;
  align-items: stretch;
  gap: 18rpx;
  background:
    radial-gradient(circle at 8% 10%, rgba(255,255,255,.9), transparent 160rpx),
    linear-gradient(105deg, #fff8e9, #fff0e5);
}
.photo { flex: 0 0 238rpx; width: 238rpx; height: 220rpx; border-radius: 20rpx; background: #fff4e6; }
.copy { min-width: 0; flex: 1; display: flex; flex-direction: column; justify-content: center; gap: 10rpx; }
.kicker { color: #a55b24; font-size: 24rpx; font-weight: 900; }
.title { color: #7a2d1f; font-size: 34rpx; line-height: 1.18; font-weight: 950; }
.desc, .quota { color: #75675f; font-size: 25rpx; line-height: 1.45; }
.quota { color: #ef4f52; font-weight: 900; }
.steps, .form { margin-top: 18rpx; }
.step { display: flex; gap: 12rpx; align-items: center; padding: 16rpx 0; color: #4b3a33; font-size: 27rpx; border-bottom: 1rpx solid #f4e6dc; }
.step:last-child { border-bottom: 0; }
.check { width: 42rpx; height: 42rpx; border-radius: 50%; display: inline-flex; align-items: center; justify-content: center; background: #e9f7e4; color: #399842; font-weight: 950; }
.step.pending .check { background: #fff2df; color: #d06a22; }
.step-copy { flex: 1; min-width: 0; display: flex; align-items: center; justify-content: space-between; gap: 12rpx; }
.step-action { flex: 0 0 auto; min-width: 116rpx; height: 46rpx; padding: 0 16rpx; border-radius: 999rpx; background: #fff0ef; color: #ef4f52; font-size: 22rpx; font-weight: 900; line-height: 46rpx; }
.label { color: #321f18; font-size: 28rpx; font-weight: 900; }
.form-head { display: flex; align-items: center; justify-content: space-between; gap: 16rpx; }
.address-badge { padding: 8rpx 14rpx; border-radius: 999rpx; background: #e9f7e4; color: #399842; font-size: 22rpx; font-weight: 900; }
.address-card {
  margin-top: 16rpx;
  padding: 20rpx;
  border-radius: 18rpx;
  background: #fffaf6;
  border: 1rpx solid #f1dfd4;
}
.address-line { display: flex; align-items: center; gap: 18rpx; color: #4b3a33; font-size: 27rpx; font-weight: 800; }
.receiver { color: #321f18; font-weight: 950; }
.address-detail { display: block; margin-top: 10rpx; color: #75675f; font-size: 25rpx; line-height: 1.45; }
.address-form { margin-top: 16rpx; display: grid; gap: 14rpx; }
.edit-address { width: 100%; margin-top: 16rpx; }
.address-actions { display: grid; grid-template-columns: 1fr 1fr; gap: 12rpx; }
.address-actions .save-address:only-child { grid-column: 1 / -1; }
.save-address, .cancel-address { width: 100%; }
.claim-status { display: block; margin-top: 14rpx; color: #75675f; font-size: 25rpx; line-height: 1.45; }
.submit { width: 100%; margin-top: 18rpx; }
.submit.disabled { opacity: .62; }

@media (max-width: 360px) {
  .hero {
    flex-direction: column;
  }

  .photo {
    flex-basis: auto;
    width: 100%;
    height: 260rpx;
  }
}
</style>
