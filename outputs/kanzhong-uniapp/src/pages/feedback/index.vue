<template>
  <view class="plain-page">
    <KzHeader title="提交真实反馈" subtitle="写下真实体验，队长审核通过后计入贡献" back />

    <KzCard class="form">
      <view class="accent-line" />
      <view class="field">
        <text class="label">选择产品</text>
        <picker :range="productNames" :value="productIndex" @change="onPickProduct">
          <view class="field-input picker">{{ selectedProduct?.name || '请选择产品' }}<text>〉</text></view>
        </picker>
      </view>
      <view class="field">
        <text class="label">使用时长</text>
        <input v-model="form.duration" class="field-input" placeholder="例如：使用 7 天 / 已回购 2 次" />
      </view>
      <view class="field">
        <text class="label">喜欢的地方</text>
        <textarea v-model="form.likes" class="field-textarea" maxlength="300" placeholder="说说真实优点、适合人群、使用感受" />
      </view>
      <view class="field">
        <text class="label">不满意或提醒</text>
        <textarea v-model="form.dislikes" class="field-textarea" maxlength="300" placeholder="也可以写踩坑点，真实反馈更有价值" />
      </view>
      <view class="upload-grid">
        <ImageUploader v-model="form.imageUrls" label="+ 实拍图" kind="feedback-image" />
        <ImageUploader v-model="form.proofUrls" label="+ 购物截图" kind="feedback-proof" />
      </view>
      <button class="primary-btn submit" :disabled="submitting" @tap="submit">提交给队长审核</button>
    </KzCard>
  </view>
</template>

<script setup lang="ts">
import { computed, reactive, ref } from 'vue'
import { onLoad, onShow } from '@dcloudio/uni-app'
import KzCard from '../../components/KzCard.vue'
import KzHeader from '../../components/KzHeader.vue'
import ImageUploader from '../../components/ImageUploader.vue'
import { getProducts, submitFeedback, type Product } from '../../api/dui'
import { ApiError } from '../../api/request'
import { requireLogin, toast } from '../../utils/nativeData'

const products = ref<Product[]>([])
const productIndex = ref(0)
const productId = ref(0)
const submitting = ref(false)
const form = reactive({
  duration: '',
  likes: '',
  dislikes: '',
  imageUrls: [] as string[],
  proofUrls: [] as string[]
})

onLoad((query) => {
  productId.value = Number(query?.productId || 0)
})
onShow(load)

const productNames = computed(() => products.value.map(item => item.name))
const selectedProduct = computed(() => products.value[productIndex.value])

async function load() {
  products.value = await getProducts()
  const found = products.value.findIndex(item => item.id === productId.value)
  productIndex.value = found >= 0 ? found : 0
}

function onPickProduct(event: any) {
  productIndex.value = Number(event.detail.value || 0)
}

async function submit() {
  if (!selectedProduct.value) return toast('请选择产品')
  if (!form.likes.trim() && !form.dislikes.trim()) return toast('请填写真实反馈')
  submitting.value = true
  try {
    await submitFeedback({
      productId: selectedProduct.value.id,
      duration: form.duration,
      likes: form.likes,
      dislikes: form.dislikes,
      imageUrls: form.imageUrls,
      proofUrls: form.proofUrls
    })
    uni.redirectTo({ url: '/pages/native-page/index?key=feedback-submit-success' })
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin()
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
  gap: 24rpx;
  background: rgba(255,255,255,.95);
}
.accent-line { width: 82rpx; height: 10rpx; border-radius: 999rpx; background: #ef4f52; }
.field { display: flex; flex-direction: column; gap: 12rpx; }
.label { color: #321f18; font-size: 28rpx; font-weight: 900; }
.picker { display: flex; align-items: center; justify-content: space-between; color: #4f3930; }
.upload-grid { display: grid; grid-template-columns: minmax(0, 1fr); gap: 18rpx; }
.submit { width: 100%; margin-top: 6rpx; }
</style>
