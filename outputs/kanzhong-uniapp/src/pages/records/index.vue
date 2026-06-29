<template>
  <view class="plain-page">
    <KzHeader title="我的记录" subtitle="查看反馈、实拍、推荐和纪念品进度" back />

    <view class="tabs">
      <button :class="{ active: tab === 'feedback' }" @tap="tab = 'feedback'"><text>反馈</text><text class="tab-count">{{ records.feedback.length }}</text></button>
      <button :class="{ active: tab === 'proof' }" @tap="tab = 'proof'"><text>实拍</text><text class="tab-count">{{ records.proofUploads.length }}</text></button>
      <button :class="{ active: tab === 'recommend' }" @tap="tab = 'recommend'"><text>推荐</text><text class="tab-count">{{ records.recommendations.length }}</text></button>
      <button :class="{ active: tab === 'souvenir' }" @tap="tab = 'souvenir'"><text>纪念品</text><text class="tab-count">{{ records.souvenirClaims.length }}</text></button>
    </view>

    <view v-if="tab === 'feedback'" class="list">
      <view v-for="item in records.feedback" :key="item.id" class="record-card">
        <view class="record-head">
          <view>
            <text class="title">{{ item.productName || '产品反馈' }}</text>
            <text class="meta">{{ item.teamName || '看中小队' }} · {{ formatTime(item.createdAt) }}</text>
          </view>
          <StatusTag :status="item.status" />
        </view>
        <view class="detail-grid">
          <text v-if="item.duration">使用时长：{{ item.duration }}</text>
          <text v-if="item.reviewedAt">审核时间：{{ formatTime(item.reviewedAt) }}</text>
        </view>
        <text class="desc">{{ feedbackText(item) }}</text>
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
        <text v-if="item.reviewNote" class="note">审核备注：{{ item.reviewNote }}</text>
      </view>
      <view v-if="!records.feedback.length" class="empty">
        <text>还没有提交反馈</text>
        <button class="ghost-btn" @tap="go('/pages/feedback/index')">去写反馈</button>
      </view>
    </view>

    <view v-if="tab === 'proof'" class="list">
      <view v-for="item in records.proofUploads" :key="item.id" class="record-card">
        <view class="record-head">
          <view>
            <text class="title">{{ item.productName || '实拍资料' }}</text>
            <text class="meta">{{ proofKindText(item.kind) }} · {{ proofImageCount(item.imageUrls) }} 张 · {{ formatTime(item.createdAt) }}</text>
          </view>
          <StatusTag :status="item.status" />
        </view>
        <view class="detail-grid">
          <text v-if="item.teamName">{{ item.teamName }}</text>
          <text v-if="item.reviewedAt">审核时间：{{ formatTime(item.reviewedAt) }}</text>
        </view>
        <text class="desc">{{ item.note || '已提交实拍或购物截图' }}</text>
        <view v-if="imageList(item.imageUrls).length" class="evidence">
          <view class="evidence-group">
            <text>上传图片</text>
            <view class="thumbs">
              <image v-for="src in imageList(item.imageUrls)" :key="src" :src="src" mode="aspectFill" @tap="previewImages(imageList(item.imageUrls), src)" />
            </view>
          </view>
        </view>
        <text v-if="item.reviewNote" class="note">审核备注：{{ item.reviewNote }}</text>
      </view>
      <view v-if="!records.proofUploads.length" class="empty">
        <text>还没有上传实拍资料</text>
        <button class="ghost-btn" @tap="go('/pages/upload/index')">去上传</button>
      </view>
    </view>

    <view v-if="tab === 'recommend'" class="list">
      <view v-for="item in records.recommendations" :key="item.id" class="record-card">
        <view class="record-head">
          <view>
            <text class="title">{{ item.name }}</text>
            <text class="meta">{{ item.teamName || '未指定小队' }} · {{ formatTime(item.createdAt) }}</text>
          </view>
          <StatusTag :status="item.status" />
        </view>
        <view class="detail-grid">
          <text v-if="item.category">分类：{{ item.category }}</text>
          <text v-if="item.channel">渠道：{{ item.channel }}</text>
          <text v-if="item.referencePrice">参考价：{{ item.referencePrice }}</text>
          <text v-if="item.relation">关系：{{ item.relation }}</text>
        </view>
        <text class="desc">{{ item.reason || '已提交产品推荐' }}</text>
        <view v-if="imageList(item.imageUrls).length" class="evidence">
          <view class="evidence-group">
            <text>推荐图片</text>
            <view class="thumbs">
              <image v-for="src in imageList(item.imageUrls)" :key="src" :src="src" mode="aspectFill" @tap="previewImages(imageList(item.imageUrls), src)" />
            </view>
          </view>
        </view>
        <text v-if="item.reviewNote" class="note">审核备注：{{ item.reviewNote }}</text>
        <button v-if="item.createdProductId" class="inline-action" @tap="goProduct(item.createdProductId)">去参与产品</button>
      </view>
      <view v-if="!records.recommendations.length" class="empty">
        <text>还没有推荐产品</text>
        <button class="ghost-btn" @tap="go('/pages/recommend/index')">去推荐</button>
      </view>
    </view>

    <view v-if="tab === 'souvenir'" class="list">
      <view v-for="item in records.souvenirClaims" :key="item.id" class="record-card">
        <view class="record-head">
          <view>
            <text class="title">{{ item.souvenirName || '小队纪念品' }}</text>
            <text class="meta">{{ item.teamName || '看中小队' }} · {{ formatTime(item.createdAt) }}</text>
          </view>
          <StatusTag :status="item.status" />
        </view>
        <view class="detail-grid">
          <text v-if="item.receiverName">收件人：{{ item.receiverName }}</text>
          <text v-if="item.receiverPhone">电话：{{ item.receiverPhone }}</text>
          <text v-if="item.updatedAt">更新时间：{{ formatTime(item.updatedAt) }}</text>
        </view>
        <text class="desc">{{ addressText(item) }}</text>
      </view>
      <view v-if="!records.souvenirClaims.length" class="empty">
        <text>还没有纪念品记录</text>
        <button class="ghost-btn" @tap="go('/pages/souvenir/index')">去查看条件</button>
      </view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { reactive, ref } from 'vue'
import { onLoad, onShow } from '@dcloudio/uni-app'
import KzHeader from '../../components/KzHeader.vue'
import StatusTag from '../../components/StatusTag.vue'
import { getMineRecords, type MineRecords, type ProductFeedback, type ProofUpload } from '../../api/dui'
import { ApiError } from '../../api/request'
import { normalizeImageUrl, requireLogin, toast } from '../../utils/nativeData'

const tab = ref<'feedback' | 'proof' | 'recommend' | 'souvenir'>('feedback')
const records = reactive<MineRecords>({
  feedback: [],
  proofUploads: [],
  recommendations: [],
  souvenirClaims: []
})

onLoad((query) => {
  if (query?.tab === 'proof') tab.value = 'proof'
  if (query?.tab === 'recommend') tab.value = 'recommend'
  if (query?.tab === 'souvenir') tab.value = 'souvenir'
})
onShow(load)

async function load() {
  try {
    const data = await getMineRecords()
    records.feedback = data.feedback || []
    records.proofUploads = data.proofUploads || []
    records.recommendations = data.recommendations || []
    records.souvenirClaims = data.souvenirClaims || []
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin('/pages/records/index')
    else toast('记录加载失败')
  }
}

function proofKindText(kind?: string) {
  if (kind === 'receipt') return '购物截图'
  if (kind === 'supplement') return '补充资料'
  return '产品实拍'
}

function proofImageCount(imageUrls?: ProofUpload['imageUrls']) {
  return imageList(imageUrls).length
}

function feedbackText(item: ProductFeedback) {
  const parts = [
    item.likes ? `喜欢：${item.likes}` : '',
    item.dislikes ? `不满意：${item.dislikes}` : ''
  ].filter(Boolean)
  return parts.join('\n') || '已提交真实反馈'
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

function previewImages(urls: string[], current: string) {
  const list = urls.filter(Boolean)
  if (!list.length) return
  uni.previewImage({ urls: list, current })
}

function addressText(item: MineRecords['souvenirClaims'][number]) {
  const address = [item.province, item.city, item.district, item.detail].filter(Boolean).join('')
  return address || '等待队长处理领取申请'
}

function formatTime(value?: string) {
  if (!value) return ''
  const date = new Date(value)
  if (Number.isNaN(date.getTime())) return value
  const pad = (num: number) => String(num).padStart(2, '0')
  return `${date.getFullYear()}-${pad(date.getMonth() + 1)}-${pad(date.getDate())}`
}

function goProduct(productId: number) {
  uni.setStorageSync('kanzhongPendingProductId', productId)
  uni.switchTab({ url: '/pages/product/index' })
}

function go(url: string) {
  uni.navigateTo({ url })
}
</script>

<style scoped>
.tabs { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 8rpx; margin-bottom: 22rpx; padding: 8rpx; border-radius: 999rpx; background: rgba(255,255,255,.82); border: 1rpx solid #f0ded6; }
.tabs button { min-width: 0; height: 66rpx; border-radius: 999rpx; background: transparent; color: #73635c; font-size: 25rpx; font-weight: 850; white-space: nowrap; display: inline-flex; align-items: center; justify-content: center; gap: 7rpx; line-height: 1; }
.tab-count { min-width: 28rpx; height: 28rpx; padding: 0 7rpx; border-radius: 999rpx; display: inline-flex; align-items: center; justify-content: center; background: #f2e7e0; color: #9b8378; font-size: 18rpx; font-weight: 950; line-height: 1; box-sizing: border-box; }
.tabs button.active { background: #fff0ef; border-color: #ffb5af; color: #ef4f52; }
.tabs button.active .tab-count { background: #ef4f52; color: #fff; }
.list { display: flex; flex-direction: column; gap: 16rpx; }
.record-card { width: 100%; padding: 24rpx; border: 1rpx solid #f0ded6; border-radius: 20rpx; background: rgba(255,255,255,.95); box-shadow: 0 16rpx 42rpx rgba(98,48,28,.08); box-sizing: border-box; }
.record-head { display: flex; justify-content: space-between; align-items: flex-start; gap: 18rpx; }
.record-head view { min-width: 0; }
.title { display: block; color: #321f18; font-size: 31rpx; font-weight: 950; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.meta { display: block; margin-top: 8rpx; color: #96877f; font-size: 23rpx; line-height: 1.4; }
.detail-grid { display: flex; flex-wrap: wrap; gap: 8rpx 14rpx; margin-top: 14rpx; }
.detail-grid text { padding: 7rpx 12rpx; border-radius: 999rpx; background: #fff8f3; color: #8a7a72; font-size: 22rpx; line-height: 1.25; }
.desc { display: block; margin-top: 16rpx; color: #65554d; font-size: 26rpx; line-height: 1.5; white-space: pre-line; }
.evidence { display: grid; gap: 14rpx; margin-top: 16rpx; }
.evidence-group { display: grid; gap: 10rpx; }
.evidence-group > text { color: #8a7a72; font-size: 23rpx; font-weight: 900; }
.thumbs { display: flex; gap: 12rpx; overflow-x: auto; padding-bottom: 4rpx; }
.thumbs image { flex: 0 0 auto; width: 128rpx; height: 128rpx; border-radius: 14rpx; background: #f7eee9; border: 1rpx solid #f0ded6; }
.note { display: block; margin-top: 12rpx; padding: 14rpx 16rpx; border-radius: 14rpx; background: #fff7f0; color: #9a684d; font-size: 24rpx; line-height: 1.45; }
.inline-action { width: 100%; height: 64rpx; margin-top: 14rpx; border-radius: 999rpx; background: #fff0ef; color: #ef4f52; font-size: 25rpx; font-weight: 900; line-height: 64rpx; }
.empty { width: 100%; padding: 24rpx; border: 1rpx solid #f0ded6; border-radius: 20rpx; display: flex; align-items: center; justify-content: space-between; gap: 16rpx; color: #75675f; font-size: 27rpx; background: rgba(255,255,255,.95); box-shadow: 0 16rpx 42rpx rgba(98,48,28,.08); box-sizing: border-box; }
.empty text { flex: 1; min-width: 0; }
.empty .ghost-btn { min-width: 170rpx; height: 62rpx; font-size: 24rpx; }
</style>
