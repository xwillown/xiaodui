<template>
  <view class="feedback-page">
    <KzHeader title="真实反馈" back />

    <view class="motivation-card">
      <view class="motivation-copy">
        <text class="motivation-title">写几句真实体验，就能点亮贡献</text>
        <text class="motivation-sub">队长审核通过后计入产品榜，小队贡献和证书进度。</text>
      </view>
      <view class="reward-stack">
        <text>+20</text>
        <text>反馈贡献</text>
      </view>
    </view>

    <KzCard class="form">
      <view class="field">
        <view class="section-title">
          <text>先选正在体验的产品</text>
          <text>写给正在观望的人看</text>
        </view>
        <picker :range="productNames" :value="productIndex" @change="onPickProduct($event)">
          <view class="product-picker">
            <image :src="productCover" mode="aspectFill" />
            <view>
              <text>{{ selectedProduct?.name || '请选择产品' }}</text>
              <text>{{ selectedProduct?.teamName || '加入小队后可提交反馈' }}</text>
            </view>
            <text>〉</text>
          </view>
        </picker>
      </view>

      <view v-if="!products.length" class="empty-products">
        <view>
          <text>暂无可反馈产品</text>
          <text>请先加入有对外展示产品的小队，再提交真实反馈。</text>
        </view>
        <button class="ghost-btn" @tap="goTeam()">去加入小队</button>
      </view>

      <view class="guide-strip">
        <view>
          <text>1</text>
          <text>用多久</text>
        </view>
        <view>
          <text>2</text>
          <text>哪里好</text>
        </view>
        <view>
          <text>3</text>
          <text>真实图片</text>
        </view>
      </view>

      <view class="field compact">
        <view class="label-row">
          <text class="label">使用时长</text>
          <text>一句话就行</text>
        </view>
        <input v-model="form.duration" class="field-input" placeholder="例如：使用 7 天 / 已回购 2 次" />
      </view>

      <view class="field">
        <view class="label-row">
          <text class="label">喜欢的地方</text>
          <text>{{ form.likes.length }}/300</text>
        </view>
        <view class="prompt-chips">
          <button v-for="item in likePrompts" :key="item" @tap="appendText('likes', item)">{{ item }}</button>
        </view>
        <textarea v-model="form.likes" class="field-textarea" maxlength="300" placeholder="说说真实优点、适合人群、使用感受" />
      </view>

      <view class="photo-nudge">
        <view>
          <text>有图更像真实体验</text>
          <text>先拍包装、质地、使用场景，后面可以一次上传</text>
        </view>
        <text>+10 可信度</text>
      </view>

      <view class="field">
        <view class="label-row">
          <text class="label">不满意或提醒</text>
          <text>{{ form.dislikes.length }}/300</text>
        </view>
        <view class="prompt-chips muted">
          <button v-for="item in dislikePrompts" :key="item" @tap="appendText('dislikes', item)">{{ item }}</button>
        </view>
        <textarea v-model="form.dislikes" class="field-textarea" maxlength="300" placeholder="也可以写踩坑点，真实反馈更有价值" />
      </view>

      <view class="photo-section">
        <view class="section-title">
          <text>加图片，更容易通过</text>
          <text>真实实拍会让反馈更可信</text>
        </view>
        <view class="upload-grid">
          <view class="upload-card">
            <view class="upload-copy">
              <text>晒一张实拍</text>
              <text>包装、质地、上脸、使用场景都可以</text>
            </view>
            <ImageUploader v-model="form.imageUrls" label="+ 添加实拍图" kind="feedback-image" />
          </view>
          <view class="upload-card soft">
            <view class="upload-copy">
              <text>购物截图选填</text>
              <text>有截图时，队长审核会更快</text>
            </view>
            <ImageUploader v-model="form.proofUrls" label="+ 添加购物截图" kind="feedback-proof" />
          </view>
        </view>
      </view>

      <view class="submit-bar">
        <view>
          <text>已填写 {{ filledCount }}/3 项</text>
          <text>{{ uploadCount ? `已上传 ${uploadCount} 张图片` : '图片可选，但很加分' }}</text>
        </view>
        <button class="primary-btn submit" :disabled="submitting || !products.length" @tap="submit()">
          {{ submitting ? '提交中...' : '提交给队长审核' }}
        </button>
      </view>
    </KzCard>
  </view>
</template>

<script setup lang="ts">
import { computed, reactive, ref } from 'vue'
import { onLoad, onShow } from '@dcloudio/uni-app'
import KzCard from '../../components/KzCard.vue'
import KzHeader from '../../components/KzHeader.vue'
import ImageUploader from '../../components/ImageUploader.vue'
import { getProducts, getTeams, submitFeedback, type Product, type Team } from '../../api/dui'
import { ApiError } from '../../api/request'
import { normalizeImageUrl, requireLogin, toast } from '../../utils/nativeData'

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
const likePrompts = ['适合谁用', '质地/味道', '效果感受', '会不会回购']
const dislikePrompts = ['不适合谁', '价格提醒', '使用门槛', '包装/物流']

onLoad((query) => {
  productId.value = Number(query?.productId || 0)
})
onShow(load)

const productNames = computed(() => products.value.map(item => item.name))
const selectedProduct = computed(() => products.value[productIndex.value])
const productCover = computed(() => normalizeImageUrl(selectedProduct.value?.imageUrl, '/static/legacy/product-assets/images/product-main.png'))
const uploadCount = computed(() => form.imageUrls.length + form.proofUrls.length)
const filledCount = computed(() => [form.duration.trim(), form.likes.trim(), form.dislikes.trim()].filter(Boolean).length)

async function load() {
  try {
    const [productRows, teamRows] = await Promise.all([getProducts(), getTeams()])
    products.value = filterJoinedTeamProducts(productRows, teamRows)
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin('/pages/feedback/index')
    else toast('产品加载失败')
    products.value = []
  }
  const found = products.value.findIndex(item => item.id === productId.value)
  productIndex.value = found >= 0 ? found : 0
}

function filterJoinedTeamProducts(productRows: Product[], teamRows: Team[]) {
  const joinedTeamIds = new Set(
    teamRows
      .filter((team) => Number(team.joined) === 1 || Boolean(team.role))
      .map((team) => Number(team.id))
  )
  return productRows.filter((product) => joinedTeamIds.has(Number(product.currentTeamId || 0)))
}

function onPickProduct(event: any) {
  productIndex.value = Number(event.detail.value || 0)
}

function goTeam() {
  uni.switchTab({ url: '/pages/team/index' })
}

function appendText(field: 'likes' | 'dislikes', text: string) {
  const current = form[field].trim()
  const next = current ? `${current}；${text}：` : `${text}：`
  form[field] = next.slice(0, 300)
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
    else toast(error instanceof ApiError && error.message ? error.message : '提交失败')
  } finally {
    submitting.value = false
  }
}
</script>

<style scoped>
.feedback-page {
  min-height: 100vh;
  padding: 0 24rpx 150rpx;
  background: linear-gradient(180deg, #fff8f5 0%, #fffdfb 48%, #fff8f2 100%);
  color: #2d1710;
}

.motivation-card {
  position: relative;
  margin: 18rpx 0 22rpx;
  min-height: 154rpx;
  padding: 28rpx;
  border-radius: 28rpx;
  background:
    linear-gradient(135deg, rgba(239, 79, 82, .12), rgba(255, 215, 167, .28)),
    #fff;
  border: 1rpx solid #f2d7d0;
  box-shadow: 0 18rpx 42rpx rgba(98, 48, 28, .08);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20rpx;
  box-sizing: border-box;
}

.motivation-copy {
  min-width: 0;
  display: grid;
  gap: 10rpx;
}

.motivation-title {
  color: #2d1710;
  font-size: 34rpx;
  font-weight: 950;
  line-height: 1.18;
}

.motivation-sub {
  color: #7d6b62;
  font-size: 24rpx;
  line-height: 1.35;
}

.reward-stack {
  flex: 0 0 134rpx;
  height: 118rpx;
  border-radius: 24rpx;
  background: #ef4f52;
  color: #fff;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  box-shadow: 0 14rpx 28rpx rgba(239, 79, 82, .22);
}

.reward-stack text:first-child {
  font-size: 38rpx;
  font-weight: 950;
  line-height: 1;
}

.reward-stack text:last-child {
  margin-top: 8rpx;
  font-size: 20rpx;
  font-weight: 850;
}

.form {
  position: relative;
  display: flex;
  flex-direction: column;
  gap: 44rpx;
  background: rgba(255,255,255,.95);
}

.section-title,
.label-row {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 18rpx;
}

.section-title text:first-child,
.label {
  color: #321f18;
  font-size: 29rpx;
  font-weight: 950;
}

.section-title text:last-child,
.label-row text:last-child {
  color: #9a857b;
  font-size: 22rpx;
  font-weight: 750;
  white-space: nowrap;
}

.field {
  display: flex;
  flex-direction: column;
  gap: 18rpx;
}

.field.compact {
  gap: 16rpx;
}

.product-picker {
  min-height: 128rpx;
  padding: 14rpx;
  border-radius: 22rpx;
  border: 1rpx solid #f0ded6;
  background: #fffaf7;
  display: grid;
  grid-template-columns: 94rpx minmax(0, 1fr) 28rpx;
  align-items: center;
  gap: 16rpx;
  box-sizing: border-box;
}

.product-picker image {
  width: 94rpx;
  height: 94rpx;
  border-radius: 18rpx;
  background: #f7eee8;
}

.product-picker view {
  min-width: 0;
  display: grid;
  gap: 8rpx;
}

.product-picker view text {
  display: block;
  min-width: 0;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.product-picker view text:first-child {
  color: #3a251d;
  font-size: 27rpx;
  font-weight: 900;
}

.product-picker view text:last-child,
.product-picker > text {
  color: #9a857b;
  font-size: 23rpx;
}

.guide-strip {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12rpx;
}

.guide-strip view {
  min-width: 0;
  height: 78rpx;
  border-radius: 18rpx;
  background: #fff4f1;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10rpx;
  color: #ef4f52;
}

.guide-strip text:first-child {
  width: 34rpx;
  height: 34rpx;
  border-radius: 50%;
  background: #ef4f52;
  color: #fff;
  font-size: 20rpx;
  line-height: 34rpx;
  text-align: center;
  font-weight: 950;
}

.guide-strip text:last-child {
  font-size: 22rpx;
  font-weight: 900;
  white-space: nowrap;
}

.prompt-chips {
  display: flex;
  flex-wrap: wrap;
  gap: 10rpx;
}

.prompt-chips button {
  height: 52rpx;
  padding: 0 18rpx;
  border-radius: 999rpx;
  background: #fff2ef;
  color: #ef4f52;
  font-size: 22rpx;
  font-weight: 850;
  line-height: 52rpx;
}

.prompt-chips.muted button {
  background: #fff8f3;
  color: #9b6a4e;
}

.prompt-chips button::after {
  border: 0;
}

.field-input,
.field-textarea {
  width: 100%;
  border-radius: 18rpx;
  border: 1rpx solid #eadbd2;
  background: #fffdfc;
  box-sizing: border-box;
  color: #3a251d;
  font-size: 27rpx;
}

.field-input {
  min-height: 92rpx;
  padding: 24rpx 26rpx;
  line-height: 1.45;
}

.field-textarea {
  min-height: 218rpx;
  padding: 28rpx 26rpx;
  line-height: 1.55;
}

.photo-nudge {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 18rpx;
  padding: 18rpx 20rpx;
  border-radius: 22rpx;
  background: linear-gradient(135deg, #fff6df, #fff1eb);
  border: 1rpx solid #f2d7c0;
}

.photo-nudge view {
  min-width: 0;
  display: grid;
  gap: 6rpx;
}

.photo-nudge view text:first-child {
  color: #6d3d19;
  font-size: 26rpx;
  font-weight: 950;
}

.photo-nudge view text:last-child {
  color: #8f7565;
  font-size: 22rpx;
  line-height: 1.35;
}

.photo-nudge > text {
  flex: 0 0 auto;
  min-width: 114rpx;
  height: 48rpx;
  padding: 0 12rpx;
  border-radius: 999rpx;
  background: #fff;
  color: #d9821f;
  font-size: 21rpx;
  font-weight: 950;
  line-height: 48rpx;
  text-align: center;
}

.photo-section {
  display: grid;
  gap: 24rpx;
}

.upload-grid {
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  gap: 26rpx;
}

.upload-card {
  display: grid;
  gap: 22rpx;
  padding: 24rpx;
  border-radius: 24rpx;
  border: 1rpx solid #f2d7d0;
  background: #fff7f5;
}

.upload-card.soft {
  background: #fffaf6;
}

.upload-copy {
  display: grid;
  gap: 6rpx;
}

.upload-copy text:first-child {
  color: #321f18;
  font-size: 27rpx;
  font-weight: 950;
}

.upload-copy text:last-child {
  color: #806f66;
  font-size: 23rpx;
  line-height: 1.35;
}

.submit-bar {
  display: grid;
  gap: 20rpx;
  padding: 24rpx;
  margin-top: 12rpx;
  border-radius: 26rpx;
  background: #fff;
  border: 1rpx solid #f2d7d0;
  box-shadow: 0 14rpx 34rpx rgba(98, 48, 28, .08);
}

.submit-bar > view {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 18rpx;
  color: #8b776f;
  font-size: 22rpx;
  font-weight: 800;
}

.submit { width: 100%; margin-top: 0; }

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
