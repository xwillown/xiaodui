<template>
  <view class="plain-page">
    <KzHeader title="上传产品实拍" subtitle="补充图片资料，帮助队长确认真实使用" back />
    <KzCard class="form">
      <view class="accent-line" />
      <text class="label">上传类型</text>
      <view class="chips">
        <button v-for="item in kinds" :key="item.value" :class="{ active: kind === item.value }" @tap="kind = item.value">{{ item.label }}</button>
      </view>
      <text class="label">对应产品</text>
      <view class="product-list">
        <button
          v-for="item in products"
          :key="item.id"
          :class="{ active: productId === item.id }"
          @tap="productId = item.id"
        >
          <image :src="normalizeImageUrl(item.imageUrl, '/static/legacy/product-assets/images/product-main.png')" mode="aspectFill" />
          <view>
            <text>{{ item.name }}</text>
            <text>{{ item.subtitle || '选择这件产品作为审核依据' }}</text>
          </view>
        </button>
      </view>
      <view v-if="!products.length" class="empty-products">
        <view>
          <text>暂无可上传产品</text>
          <text>请先加入有对外展示产品的小队，再上传实拍或购物截图。</text>
        </view>
        <button class="ghost-btn" @tap="goTeam()">去加入小队</button>
      </view>
      <text class="label">图片</text>
      <ImageUploader v-model="imageUrls" label="+ 选择图片" :kind="kind" />
      <text class="label">备注</text>
      <textarea v-model="note" class="field-textarea" placeholder="可说明产品来源、使用场景或需要队长注意的点" />
      <button class="primary-btn submit" :disabled="submitting || !products.length" @tap="submit()">{{ submitting ? '提交中' : '提交上传记录' }}</button>
    </KzCard>
  </view>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { onLoad, onShow } from '@dcloudio/uni-app'
import KzCard from '../../components/KzCard.vue'
import KzHeader from '../../components/KzHeader.vue'
import ImageUploader from '../../components/ImageUploader.vue'
import { getProducts, getTeams, uploadProofRecord, type Product, type Team } from '../../api/dui'
import { ApiError } from '../../api/request'
import { normalizeImageUrl, requireLogin, toast } from '../../utils/nativeData'

const kinds = [
  { label: '产品实拍', value: 'product' },
  { label: '购物截图', value: 'receipt' },
  { label: '补充资料', value: 'supplement' }
]
const kind = ref('product')
const productId = ref(0)
const products = ref<Product[]>([])
const imageUrls = ref<string[]>([])
const note = ref('')
const submitting = ref(false)

onLoad((query) => {
  productId.value = Number(query?.productId || 0)
})
onShow(loadProducts)

async function loadProducts() {
  try {
    const [productRows, teamRows] = await Promise.all([getProducts(), getTeams()])
    products.value = filterJoinedTeamProducts(productRows, teamRows)
    const found = products.value.some((product) => product.id === productId.value)
    if (!found) productId.value = products.value[0]?.id || 0
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin('/pages/upload/index')
    products.value = []
  }
}

function filterJoinedTeamProducts(productRows: Product[], teamRows: Team[]) {
  const joinedTeamIds = new Set(
    teamRows
      .filter((team) => Number(team.joined) === 1 || Boolean(team.role))
      .map((team) => Number(team.id))
  )
  return productRows.filter((product) => joinedTeamIds.has(Number(product.currentTeamId || 0)))
}

function goTeam() {
  uni.switchTab({ url: '/pages/team/index' })
}

async function submit() {
  if (submitting.value) return
  if (!productId.value) return toast('请先选择对应产品')
  if (!imageUrls.value.length) return toast('请先选择图片')
  submitting.value = true
  try {
    await uploadProofRecord({ productId: productId.value, kind: kind.value, imageUrls: imageUrls.value, note: note.value })
    uni.redirectTo({ url: '/pages/native-page/index?key=upload-success' })
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin()
    else if (error instanceof ApiError && error.message) toast(error.message)
    else toast('提交失败')
  } finally {
    submitting.value = false
  }
}
</script>

<style scoped>
.form {
  position: relative;
  display: flex;
  flex-direction: column;
  gap: 20rpx;
  background: rgba(255,255,255,.95);
}
.accent-line { width: 82rpx; height: 10rpx; border-radius: 999rpx; background: #ef4f52; }
.label { color: #321f18; font-size: 28rpx; font-weight: 900; }
.chips { display: flex; gap: 12rpx; flex-wrap: wrap; }
.chips button { min-width: 0; height: 64rpx; padding: 0 24rpx; border-radius: 999rpx; border: 1rpx solid #eadbd2; background: #fff; color: #675850; font-size: 26rpx; white-space: nowrap; }
.chips button.active { color: #ef4f52; border-color: #ffb5af; background: #fff0ef; font-weight: 900; }
.product-list { display: grid; gap: 14rpx; }
.product-list button { display: grid; grid-template-columns: 92rpx minmax(0, 1fr); gap: 16rpx; align-items: center; min-width: 0; padding: 14rpx; border-radius: 18rpx; border: 1rpx solid #eadbd2; background: #fff; text-align: left; }
.product-list button.active { border-color: #ff9f9b; background: #fff5f3; }
.product-list image { width: 92rpx; height: 92rpx; border-radius: 14rpx; background: #f7eee9; }
.product-list view { display: flex; flex-direction: column; gap: 8rpx; min-width: 0; }
.product-list text:first-child { color: #321f18; font-size: 27rpx; font-weight: 900; overflow: hidden; white-space: nowrap; text-overflow: ellipsis; }
.product-list text:last-child { color: #8a7b73; font-size: 23rpx; line-height: 1.35; overflow: hidden; white-space: nowrap; text-overflow: ellipsis; }
.submit { width: 100%; }
.empty-products {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 18rpx;
  padding: 22rpx;
  border-radius: 18rpx;
  border: 1rpx solid #f0ded6;
  background: #fff8f3;
}
.empty-products view { min-width: 0; display: grid; gap: 8rpx; }
.empty-products text:first-child { color: #321f18; font-size: 27rpx; font-weight: 900; }
.empty-products text:last-child { color: #75675f; font-size: 24rpx; line-height: 1.4; }
.empty-products .ghost-btn { flex: 0 0 176rpx; height: 62rpx; font-size: 24rpx; }
</style>
