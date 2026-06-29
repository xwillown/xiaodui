<template>
  <view class="plain-page">
    <KzHeader title="荣誉证书" subtitle="认真参与小队活动，解锁更多荣誉" back />
    <view class="stats">
      <view class="stat"><text class="num">{{ unlocked }}</text><text>已获得</text></view>
      <view class="stat"><text class="num gray">{{ locked }}</text><text>待解锁</text></view>
      <view class="stat"><text class="num">{{ certificates.length }}</text><text>全部</text></view>
    </view>
    <view class="verify-box">
      <input v-model="verifyNo" placeholder="输入证书编号查询核对" confirm-type="search" @confirm="verifyByNo()" />
      <button @tap="verifyByNo()">查询</button>
    </view>
    <view class="list">
      <view v-for="cert in certificates" :key="cert.id" :class="['cert', certificateStyleOf(cert.certificateStyle).tone]" @tap="openCertificate(cert)">
        <view class="seal">
          <image
            v-if="certificatePhoto(cert)"
            :src="certificatePhoto(cert)"
            mode="aspectFill"
          />
          <image v-else src="/static/legacy/certificate-assets/images/gold-small-seal.png" mode="aspectFit" />
        </view>
        <view class="cert-copy">
          <text class="cert-en">CERTIFICATE OF HONOR</text>
          <text class="title">{{ cert.title }}</text>
          <text class="team">{{ cert.productName || cert.teamName || '看中小队' }}</text>
          <text v-if="cert.recipientName" class="recipient">授予：{{ cert.recipientName }}</text>
          <text class="desc">{{ cert.description || '完成真实反馈和实拍上传后解锁' }}</text>
          <view class="style-row">
            <text v-if="cert.version">第 {{ cert.version }} 版</text>
            <text v-if="cert.certificateNo">{{ cert.certificateNo }}</text>
            <text>{{ certificateStyleOf(cert.certificateStyle).label }}</text>
            <text v-if="cert.certificateAvatarEnabled">{{ cert.captainPhotoUrl ? '已融合队长形象照' : '待队长添加形象照' }}</text>
          </view>
          <view class="progress-row">
            <view class="progress-bar"><i :style="{ width: `${progressPercent(cert)}%` }" /></view>
            <text>{{ cert.progress || 0 }}/{{ cert.requiredCount || 3 }}</text>
          </view>
          <text v-if="cert.issuedAt" class="issued">获得时间：{{ formatTime(cert.issuedAt) }}</text>
          <button v-if="cert.status === 'unlocked' || cert.status === 'approved'" class="next-btn photo-btn" @tap.stop="openCertificate(cert)">查看证书</button>
          <button v-else class="next-btn" @tap.stop="go('/pages/feedback/index')">去提交反馈</button>
        </view>
        <StatusTag :status="cert.status" />
      </view>
      <view v-if="!certificates.length" class="empty">
        <view class="empty-copy">
          <text class="title">还没有证书进度</text>
          <text class="desc">提交真实反馈并通过审核后，会自动生成证书进度。</text>
        </view>
        <button class="ghost-btn" @tap="go('/pages/feedback/index')">去提交反馈</button>
      </view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import KzHeader from '../../components/KzHeader.vue'
import StatusTag from '../../components/StatusTag.vue'
import { getCertificates, verifyCertificate, type Certificate } from '../../api/dui'
import { ApiError } from '../../api/request'
import { certificateStyleOf } from '../../utils/certificateStyles'
import { normalizeImageUrl, requireLogin, toast } from '../../utils/nativeData'

const certificates = ref<Certificate[]>([])
const verifyNo = ref('')
onShow(load)
const unlocked = computed(() => certificates.value.filter(item => item.status === 'unlocked' || item.status === 'approved').length)
const locked = computed(() => Math.max(certificates.value.length - unlocked.value, 0))

async function load() {
  try {
    certificates.value = await getCertificates()
  } catch (error) {
    if (error instanceof ApiError && error.statusCode === 401) requireLogin('/pages/certificates/index')
    else toast('证书加载失败')
  }
}

function progressPercent(cert: Certificate) {
  const total = Number(cert.requiredCount || 3)
  if (!total) return 0
  return Math.max(0, Math.min(100, Math.round((Number(cert.progress || 0) / total) * 100)))
}

function formatTime(value?: string) {
  if (!value) return ''
  const date = new Date(value)
  if (Number.isNaN(date.getTime())) return value
  const pad = (num: number) => String(num).padStart(2, '0')
  return `${date.getFullYear()}-${pad(date.getMonth() + 1)}-${pad(date.getDate())}`
}

function certificatePhoto(cert: Certificate) {
  return normalizeImageUrl(cert.captainPhotoUrl || cert.personalPhotoUrl || '')
}

async function verifyByNo() {
  const no = verifyNo.value.trim()
  if (!no) {
    toast('请输入证书编号')
    return
  }
  try {
    const cert = await verifyCertificate(no)
    uni.navigateTo({ url: `/pages/certificates/detail?id=${cert.id}&no=${encodeURIComponent(no)}&verify=1` })
  } catch (error) {
    if (error instanceof ApiError && error.message) toast(error.message)
    else toast('没有查询到该证书编号')
  }
}

function openCertificate(cert: Certificate) {
  if (!cert.id) return
  uni.navigateTo({ url: `/pages/certificates/detail?id=${cert.id}` })
}

function go(url: string) {
  uni.navigateTo({ url })
}
</script>

<style scoped>
.stats { display: flex; gap: 12rpx; margin-bottom: 22rpx; }
.stat { flex: 1; min-width: 0; min-height: 132rpx; padding: 18rpx 10rpx; border: 1rpx solid #f0ded6; border-radius: 20rpx; text-align: center; color: #75675f; font-size: 24rpx; background: rgba(255,255,255,.94); box-shadow: 0 12rpx 30rpx rgba(98,48,28,.06); box-sizing: border-box; display: flex; flex-direction: column; align-items: center; justify-content: center; }
.num { display: block; color: #ef4f52; font-size: 42rpx; font-weight: 950; margin-bottom: 8rpx; }
.gray { color: #73787d; }
.verify-box {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 128rpx;
  gap: 12rpx;
  margin-bottom: 22rpx;
  padding: 14rpx;
  border: 1rpx solid #f0ded6;
  border-radius: 20rpx;
  background: rgba(255,255,255,.94);
  box-shadow: 0 12rpx 30rpx rgba(98,48,28,.06);
}
.verify-box input {
  min-width: 0;
  height: 68rpx;
  padding: 0 18rpx;
  border-radius: 16rpx;
  background: #fff8f3;
  color: #321f18;
  font-size: 25rpx;
  box-sizing: border-box;
}
.verify-box button {
  width: 128rpx;
  height: 68rpx;
  border-radius: 16rpx;
  background: #231610;
  color: #fff;
  font-size: 25rpx;
  font-weight: 900;
  display: flex;
  align-items: center;
  justify-content: center;
}
.list { display: flex; flex-direction: column; gap: 16rpx; }
.cert {
  position: relative;
  width: 100%;
  min-height: 224rpx;
  padding: 24rpx;
  border: 1rpx solid #d6c07f;
  border-radius: 20rpx;
  box-shadow: 0 16rpx 42rpx rgba(98,48,28,.08);
  display: flex;
  gap: 18rpx;
  align-items: flex-start;
  background: linear-gradient(135deg, #fffaf0, #fffdf8 52%, #f4ead4);
  box-sizing: border-box;
  overflow: hidden;
}
.cert::before {
  content: "";
  position: absolute;
  inset: 14rpx;
  border: 1rpx solid rgba(189, 166, 109, .58);
  border-radius: 16rpx;
  pointer-events: none;
}
.cert::after {
  content: "";
  position: absolute;
  right: -80rpx;
  bottom: -120rpx;
  width: 300rpx;
  height: 300rpx;
  border-radius: 50%;
  background: rgba(255, 255, 255, .34);
  pointer-events: none;
}
.seal {
  flex: 0 0 76rpx;
  width: 76rpx;
  height: 76rpx;
  border-radius: 50%;
  background: #fff7e6;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  z-index: 1;
}
.seal image { width: 100%; height: 100%; }
.seal image[src*="gold-small-seal"] { width: 58rpx; height: 58rpx; }
.cert-copy { flex: 1; min-width: 0; position: relative; z-index: 1; }
.cert-en { display: block; color: #9d8d5c; font-size: 18rpx; letter-spacing: 0; }
.title { display: block; color: #321f18; font-size: 32rpx; font-weight: 950; }
.team { display: block; margin-top: 6rpx; color: #a55b24; font-size: 23rpx; font-weight: 850; }
.recipient { display: block; margin-top: 6rpx; color: #321f18; font-size: 24rpx; font-weight: 900; }
.desc { display: block; margin-top: 10rpx; color: #75675f; font-size: 25rpx; line-height: 1.45; }
.style-row { display: flex; flex-wrap: wrap; gap: 8rpx; margin-top: 12rpx; }
.style-row text { height: 38rpx; padding: 0 14rpx; border-radius: 999rpx; background: rgba(255,255,255,.62); color: #8d6b37; font-size: 20rpx; font-weight: 850; display: flex; align-items: center; }
.progress-row { display: flex; gap: 12rpx; align-items: center; margin-top: 14rpx; color: #a55b24; font-size: 24rpx; font-weight: 850; }
.progress-row text { flex: 0 0 auto; }
.progress-bar { height: 14rpx; border-radius: 999rpx; background: #f2dfc6; overflow: hidden; }
.progress-row .progress-bar { flex: 1; min-width: 0; }
.progress-bar i { display: block; height: 100%; border-radius: inherit; background: linear-gradient(90deg, #ef4f52, #f2aa3d); }
.issued { display: block; margin-top: 12rpx; color: #8a766f; font-size: 23rpx; }
.next-btn {
  width: 190rpx;
  height: 56rpx;
  margin: 14rpx 0 0;
  border-radius: 999rpx;
  background: #fff0ef;
  color: #ef4f52;
  font-size: 23rpx;
  font-weight: 900;
  line-height: 56rpx;
}
.photo-btn {
  width: 210rpx;
}
.next-btn::after { border: 0; }
.empty { width: 100%; padding: 24rpx; border: 1rpx solid #f0ded6; border-radius: 20rpx; box-shadow: 0 16rpx 42rpx rgba(98,48,28,.08); display: flex; align-items: center; justify-content: space-between; gap: 18rpx; background: rgba(255,255,255,.94); box-sizing: border-box; }
.empty-copy { flex: 1; min-width: 0; }
.empty .ghost-btn { flex: 0 0 180rpx; height: 62rpx; font-size: 24rpx; }
.cert-gold-classic { background: linear-gradient(135deg, #fffaf0, #fffdf8 52%, #f4ead4); }
.cert-rose-warm { border-color: #e7aaa4; background: linear-gradient(135deg, #fff1f2, #fff9f7 55%, #ffe3df); }
.cert-jade-fresh { border-color: #8fc3a4; background: linear-gradient(135deg, #edf9f2, #fffdfa 55%, #dff3e8); }
.cert-blue-trust { border-color: #91add4; background: linear-gradient(135deg, #edf4ff, #fbfdff 55%, #dbe9ff); }
.cert-purple-dream { border-color: #bda7dd; background: linear-gradient(135deg, #f5efff, #fffafd 55%, #eadfff); }
.cert-red-honor { border-color: #de9b8c; background: linear-gradient(135deg, #fff0ed, #fff8f2 55%, #ffd9cf); }
.cert-cream-elegant { border-color: #d9c8a4; background: linear-gradient(135deg, #fff9ea, #fffffb 55%, #f4eadb); }
.cert-black-gold { border-color: #c8a96c; background: linear-gradient(135deg, #211811, #443020 58%, #f4dfac); }
.cert-black-gold .title,
.cert-black-gold .team,
.cert-black-gold .desc,
.cert-black-gold .cert-en,
.cert-black-gold .progress-row,
.cert-black-gold .issued { color: #fff4d2; }
.cert-green-nature { border-color: #9dbf83; background: linear-gradient(135deg, #effbea, #fffef6 55%, #d9efcf); }
.cert-silver-modern { border-color: #aeb9c4; background: linear-gradient(135deg, #f3f6f9, #ffffff 55%, #dfe6ee); }
</style>
