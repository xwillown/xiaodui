<template>
  <view :class="['certificate-card', selectedStyle.tone, { large }]">
    <view class="light-field" />
    <view class="corner corner-tl" />
    <view class="corner corner-tr" />
    <view class="corner corner-bl" />
    <view class="corner corner-br" />
    <view v-if="avatarEnabled && normalizedPhoto" class="fusion-photo">
      <image :src="normalizedPhoto" mode="aspectFill" />
      <view class="fusion-fade" />
    </view>
    <view class="certificate-inner">
      <view class="certificate-top">
        <view class="brand-mark">
          <image v-if="normalizedLogo" :src="normalizedLogo" mode="aspectFit" />
          <text v-else>{{ brandInitial }}</text>
        </view>
        <view class="certificate-badge">
          <text>{{ selectedStyle.label }}</text>
        </view>
      </view>
      <view class="certificate-body">
        <view class="certificate-copy">
          <text class="cert-en">CERTIFICATE OF HONOR</text>
          <text class="cert-title">真实体验官证书</text>
          <text class="cert-name">{{ displayProductName }}</text>
          <text class="cert-desc">{{ displayBrandName }} · {{ selectedStyle.subtitle }}</text>
          <text class="cert-team">{{ displayTeamName }}</text>
        </view>
      </view>
      <view class="certificate-foot">
        <view class="seal-mark">
          <text>真实</text>
          <text>体验</text>
        </view>
        <view class="foot-copy">
          <text>完成真实反馈后颁发</text>
          <text v-if="avatarEnabled">{{ normalizedPhoto ? '已融合形象照' : '等待选择形象照' }}</text>
        </view>
        <view class="signature">
          <text>看中小队</text>
          <view class="signature-line" />
        </view>
      </view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { certificateStyleOf } from '../utils/certificateStyles'
import { normalizeImageUrl } from '../utils/nativeData'

const props = withDefaults(defineProps<{
  productName?: string
  brandName?: string
  teamName?: string
  styleValue?: string
  avatarEnabled?: boolean | number
  photoUrl?: string
  logoUrl?: string
  large?: boolean
}>(), {
  productName: '',
  brandName: '',
  teamName: '',
  styleValue: 'gold-classic',
  avatarEnabled: false,
  photoUrl: '',
  logoUrl: '',
  large: false
})

const selectedStyle = computed(() => certificateStyleOf(props.styleValue))
const normalizedPhoto = computed(() => normalizeImageUrl(props.photoUrl || ''))
const normalizedLogo = computed(() => normalizeImageUrl(props.logoUrl || ''))
const displayProductName = computed(() => props.productName || '产品体验官')
const displayBrandName = computed(() => props.brandName || props.productName || '看中小队')
const displayTeamName = computed(() => props.teamName || '看中小队')
const brandInitial = computed(() => displayBrandName.value.trim().slice(0, 1).toUpperCase() || '证')
</script>

<style scoped>
.certificate-card {
  position: relative;
  width: 100%;
  min-height: 352rpx;
  padding: 20rpx;
  border-radius: 24rpx;
  border: 1rpx solid rgba(174, 128, 64, .38);
  overflow: hidden;
  box-sizing: border-box;
  box-shadow: 0 18rpx 42rpx rgba(87, 48, 25, .09), inset 0 0 0 8rpx rgba(255, 255, 255, .36);
}

.certificate-card.large {
  min-height: 600rpx;
  padding: 26rpx;
  border-radius: 28rpx;
}

.certificate-card::before {
  content: "";
  position: absolute;
  inset: 18rpx;
  border: 2rpx solid rgba(154, 115, 63, .34);
  border-radius: 18rpx;
  pointer-events: none;
}

.certificate-card::after {
  content: "";
  position: absolute;
  right: -90rpx;
  bottom: -120rpx;
  width: 310rpx;
  height: 310rpx;
  border-radius: 50%;
  background: rgba(255, 255, 255, .33);
  pointer-events: none;
}

.light-field {
  position: absolute;
  inset: 0;
  background:
    radial-gradient(circle at 18% 24%, rgba(255,255,255,.82), rgba(255,255,255,0) 32%),
    radial-gradient(circle at 86% 12%, rgba(255,255,255,.46), rgba(255,255,255,0) 34%),
    linear-gradient(118deg, rgba(255,255,255,.22), rgba(255,255,255,0) 46%, rgba(146,97,43,.08));
  pointer-events: none;
}

.corner {
  position: absolute;
  width: 78rpx;
  height: 78rpx;
  border-color: rgba(156, 112, 51, .46);
  pointer-events: none;
}

.large .corner {
  width: 102rpx;
  height: 102rpx;
}

.corner-tl {
  top: 30rpx;
  left: 30rpx;
  border-top: 4rpx solid;
  border-left: 4rpx solid;
  border-top-left-radius: 18rpx;
}

.corner-tr {
  top: 30rpx;
  right: 30rpx;
  border-top: 4rpx solid;
  border-right: 4rpx solid;
  border-top-right-radius: 18rpx;
}

.corner-bl {
  bottom: 30rpx;
  left: 30rpx;
  border-bottom: 4rpx solid;
  border-left: 4rpx solid;
  border-bottom-left-radius: 18rpx;
}

.corner-br {
  right: 30rpx;
  bottom: 30rpx;
  border-right: 4rpx solid;
  border-bottom: 4rpx solid;
  border-bottom-right-radius: 18rpx;
}

.fusion-photo {
  position: absolute;
  right: -6rpx;
  bottom: 0;
  width: 250rpx;
  height: 100%;
  opacity: .28;
  pointer-events: none;
}

.large .fusion-photo {
  right: -12rpx;
  width: 342rpx;
  opacity: .34;
}

.fusion-photo image {
  width: 100%;
  height: 100%;
  filter: saturate(1.02) contrast(1.04);
}

.fusion-fade {
  position: absolute;
  inset: 0;
  background: linear-gradient(90deg, rgba(255,250,240,1) 0%, rgba(255,250,240,.78) 18%, rgba(255,250,240,.18) 58%, rgba(255,250,240,0) 100%);
}

.certificate-inner {
  position: relative;
  z-index: 1;
  min-height: 312rpx;
  display: flex;
  flex-direction: column;
  gap: 18rpx;
}

.large .certificate-inner {
  min-height: 548rpx;
  gap: 32rpx;
}

.certificate-top,
.certificate-foot {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 14rpx;
}

.brand-mark {
  width: 74rpx;
  height: 74rpx;
  border-radius: 50%;
  background: rgba(255, 255, 255, .78);
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  color: #9a6436;
  font-size: 28rpx;
  font-weight: 950;
  box-shadow: 0 8rpx 18rpx rgba(88, 52, 26, .08);
}

.large .brand-mark {
  width: 92rpx;
  height: 92rpx;
  font-size: 34rpx;
}

.brand-mark image {
  width: 86%;
  height: 86%;
}

.certificate-badge {
  min-width: 0;
  height: 52rpx;
  padding: 0 20rpx;
  border-radius: 999rpx;
  background: rgba(255, 255, 255, .68);
  color: #8b5a2d;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 23rpx;
  font-weight: 950;
}

.certificate-body {
  flex: 1;
  min-height: 0;
  display: flex;
  align-items: center;
}

.large .certificate-body {
  align-items: center;
}

.certificate-copy {
  min-width: 0;
  max-width: 76%;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 10rpx;
}

.large .certificate-copy {
  max-width: 72%;
}

.cert-en {
  color: rgba(94, 70, 48, .68);
  font-size: 20rpx;
  letter-spacing: 0;
}

.large .cert-en {
  font-size: 24rpx;
}

.cert-title {
  color: #2d1b12;
  font-size: 48rpx;
  font-weight: 950;
  line-height: 1.08;
}

.large .cert-title {
  font-size: 64rpx;
}

.cert-name,
.cert-desc,
.cert-team {
  max-width: 100%;
  overflow: hidden;
  text-overflow: ellipsis;
}

.cert-name {
  color: #8d5b2f;
  font-size: 30rpx;
  font-weight: 950;
  line-height: 1.25;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
}

.large .cert-name {
  font-size: 38rpx;
}

.cert-desc {
  color: #75675f;
  font-size: 22rpx;
  line-height: 1.35;
}

.large .cert-desc {
  font-size: 26rpx;
}

.cert-team {
  height: 44rpx;
  padding: 0 18rpx;
  border-radius: 999rpx;
  background: rgba(255,255,255,.56);
  color: #9a6436;
  font-size: 22rpx;
  font-weight: 900;
  line-height: 44rpx;
  white-space: nowrap;
}

.certificate-foot {
  color: #8a766d;
  font-size: 21rpx;
  font-weight: 850;
  align-items: flex-end;
}

.seal-mark {
  flex: 0 0 78rpx;
  width: 78rpx;
  height: 78rpx;
  border: 4rpx solid rgba(203, 76, 58, .5);
  border-radius: 50%;
  color: rgba(203, 76, 58, .72);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  font-size: 18rpx;
  font-weight: 950;
  line-height: 1.08;
  transform: rotate(-12deg);
  box-sizing: border-box;
}

.large .seal-mark {
  width: 92rpx;
  height: 92rpx;
  flex-basis: 92rpx;
  font-size: 21rpx;
}

.foot-copy {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 4rpx;
}

.signature {
  flex: 0 0 128rpx;
  min-width: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 7rpx;
  color: #8d5b2f;
  font-size: 21rpx;
  font-weight: 950;
}

.signature-line {
  display: block;
  width: 100%;
  height: 2rpx;
  border-radius: 999rpx;
  background: rgba(141, 91, 47, .44);
}

.cert-gold-classic { background: linear-gradient(135deg, #fffaf0, #fffdf8 52%, #f4ead4); }
.cert-rose-warm { background: linear-gradient(135deg, #fff1f2, #fff9f7 55%, #ffe3df); }
.cert-jade-fresh { background: linear-gradient(135deg, #edf9f2, #fffdfa 55%, #dff3e8); }
.cert-blue-trust { background: linear-gradient(135deg, #edf4ff, #fbfdff 55%, #dbe9ff); }
.cert-purple-dream { background: linear-gradient(135deg, #f5efff, #fffafd 55%, #eadfff); }
.cert-red-honor { background: linear-gradient(135deg, #fff0ed, #fff8f2 55%, #ffd9cf); }
.cert-cream-elegant { background: linear-gradient(135deg, #fff9ea, #fffffb 55%, #f4eadb); }
.cert-black-gold { background: linear-gradient(135deg, #221811, #443020 58%, #f4dfac); }
.cert-green-nature { background: linear-gradient(135deg, #effbea, #fffef6 55%, #d9efcf); }
.cert-silver-modern { background: linear-gradient(135deg, #f3f6f9, #ffffff 55%, #dfe6ee); }

.cert-black-gold .brand-mark,
.cert-black-gold .certificate-badge,
.cert-black-gold .cert-team {
  background: rgba(255, 244, 210, .15);
}

.cert-black-gold text,
.cert-black-gold .cert-title,
.cert-black-gold .cert-name,
.cert-black-gold .cert-desc,
.cert-black-gold .cert-en,
.cert-black-gold .cert-team,
.cert-black-gold .certificate-foot,
.cert-black-gold .certificate-badge {
  color: #fff4d2 !important;
}
</style>
