<template>
  <view v-if="visible" class="cropper-mask">
    <view class="cropper-panel">
      <view class="cropper-head">
        <text>调整头像区域</text>
        <button @tap="cancel()">取消</button>
      </view>

      <view
        class="cropper-stage"
        :style="stageStyle"
        @touchstart="onTouchStart($event)"
        @touchmove.stop.prevent="onTouchMove($event)"
        @touchend="onTouchEnd()"
        @touchcancel="onTouchEnd()"
      >
        <view class="cropper-area" :style="stageStyle">
          <view class="cropper-image-wrap" :style="[imageWrapStyle, imageTransformStyle]">
            <image class="cropper-image" :src="src" mode="aspectFill" draggable="false" />
          </view>
          <view class="cropper-cover" />
          <view class="cropper-ring" :style="ringStyle" />
        </view>
      </view>

      <view class="cropper-tools">
        <button @tap="changeZoom(-0.12)">缩小</button>
        <view class="zoom-track">
          <view class="zoom-bar" :style="{ width: `${Math.round((zoom - 1) / 1.4 * 100)}%` }" />
        </view>
        <button @tap="changeZoom(0.12)">放大</button>
      </view>

      <view class="cropper-actions">
        <button class="ghost" @tap="reset()">重置</button>
        <button class="primary" :disabled="cropping" @tap="confirm()">{{ cropping ? '处理中' : '确定使用' }}</button>
      </view>
    </view>

    <canvas
      canvas-id="avatarCropCanvas"
      id="avatarCropCanvas"
      class="cropper-canvas"
      :style="{ width: `${outputSize}px`, height: `${outputSize}px` }"
    />
  </view>
</template>

<script setup lang="ts">
import { computed, getCurrentInstance, nextTick, ref, watch } from 'vue'

const props = defineProps<{
  visible: boolean
  src: string
}>()

const emit = defineEmits<{
  (event: 'cancel'): void
  (event: 'cropped', filePath: string): void
}>()

const stageSize = ref(320)
const cropSize = ref(220)
const imageX = ref(0)
const imageY = ref(0)
const imageWidth = ref(0)
const imageHeight = ref(0)
const naturalWidth = ref(0)
const naturalHeight = ref(0)
const baseWidth = ref(0)
const baseHeight = ref(0)
const zoom = ref(1)
const cropping = ref(false)
const outputSize = 420
const instance = getCurrentInstance()
const pinchStartDistance = ref(0)
const pinchStartZoom = ref(1)
const dragStartX = ref(0)
const dragStartY = ref(0)
const dragStartImageX = ref(0)
const dragStartImageY = ref(0)
const activeGesture = ref<'none' | 'drag' | 'pinch'>('none')

const stageStyle = computed(() => ({
  width: `${stageSize.value}px`,
  height: `${stageSize.value}px`
}))

const ringStyle = computed(() => ({
  width: `${cropSize.value}px`,
  height: `${cropSize.value}px`,
  left: `${(stageSize.value - cropSize.value) / 2}px`,
  top: `${(stageSize.value - cropSize.value) / 2}px`
}))

const imageWrapStyle = computed(() => ({
  width: `${imageWidth.value}px`,
  height: `${imageHeight.value}px`
}))

const imageTransformStyle = computed(() => ({
  transform: `translate(${imageX.value}px, ${imageY.value}px)`
}))

watch(() => [props.visible, props.src], () => {
  if (props.visible && props.src) init()
}, { immediate: true })

function init() {
  const system = uni.getSystemInfoSync()
  stageSize.value = Math.min(Math.round(system.windowWidth * 0.86), 360)
  cropSize.value = Math.round(stageSize.value * 0.68)
  uni.getImageInfo({
    src: props.src,
    success(info) {
      naturalWidth.value = Number(info.width || 1)
      naturalHeight.value = Number(info.height || 1)
      const coverScale = Math.max(cropSize.value / naturalWidth.value, cropSize.value / naturalHeight.value)
      baseWidth.value = naturalWidth.value * coverScale
      baseHeight.value = naturalHeight.value * coverScale
      zoom.value = 1
      applyZoom(true)
    },
    fail() {
      uni.showToast({ title: '图片读取失败', icon: 'none' })
      cancel()
    }
  })
}

function applyZoom(recenter = false) {
  const previousWidth = imageWidth.value || baseWidth.value
  const previousHeight = imageHeight.value || baseHeight.value
  const previousCenterX = imageX.value + previousWidth / 2
  const previousCenterY = imageY.value + previousHeight / 2
  imageWidth.value = Math.round(baseWidth.value * zoom.value)
  imageHeight.value = Math.round(baseHeight.value * zoom.value)

  if (recenter) {
    imageX.value = Math.round((stageSize.value - imageWidth.value) / 2)
    imageY.value = Math.round((stageSize.value - imageHeight.value) / 2)
  } else {
    imageX.value = Math.round(previousCenterX - imageWidth.value / 2)
    imageY.value = Math.round(previousCenterY - imageHeight.value / 2)
  }
  clampPosition()
}

function clampPosition() {
  const cropLeft = (stageSize.value - cropSize.value) / 2
  const cropTop = cropLeft
  const minX = cropLeft + cropSize.value - imageWidth.value
  const minY = cropTop + cropSize.value - imageHeight.value
  const maxX = cropLeft
  const maxY = cropTop
  imageX.value = Math.min(maxX, Math.max(minX, imageX.value))
  imageY.value = Math.min(maxY, Math.max(minY, imageY.value))
}

function changeZoom(delta: number) {
  setZoom(zoom.value + delta)
}

function setZoom(value: number, anchorX?: number, anchorY?: number) {
  const previousWidth = imageWidth.value || baseWidth.value
  const previousHeight = imageHeight.value || baseHeight.value
  const previousZoom = zoom.value
  const nextZoom = Math.min(2.4, Math.max(1, Number(value.toFixed(3))))
  if (nextZoom === previousZoom && previousWidth && previousHeight) return

  const centerX = anchorX ?? imageX.value + previousWidth / 2
  const centerY = anchorY ?? imageY.value + previousHeight / 2
  const ratioX = previousWidth ? (centerX - imageX.value) / previousWidth : 0.5
  const ratioY = previousHeight ? (centerY - imageY.value) / previousHeight : 0.5
  zoom.value = nextZoom
  imageWidth.value = Math.round(baseWidth.value * zoom.value)
  imageHeight.value = Math.round(baseHeight.value * zoom.value)
  imageX.value = Math.round(centerX - imageWidth.value * ratioX)
  imageY.value = Math.round(centerY - imageHeight.value * ratioY)
  clampPosition()
}

function reset() {
  zoom.value = 1
  applyZoom(true)
}

function touchDistance(touches: Array<{ clientX: number; clientY: number }>) {
  const [first, second] = touches
  const dx = second.clientX - first.clientX
  const dy = second.clientY - first.clientY
  return Math.sqrt(dx * dx + dy * dy)
}

function onTouchStart(event: { touches?: Array<{ clientX: number; clientY: number }> }) {
  const touches = Array.from(event.touches || [])
  if (touches.length >= 2) {
    activeGesture.value = 'pinch'
    pinchStartDistance.value = touchDistance(touches)
    pinchStartZoom.value = zoom.value
    return
  }
  const touch = touches[0]
  if (!touch) return
  activeGesture.value = 'drag'
  dragStartX.value = touch.clientX
  dragStartY.value = touch.clientY
  dragStartImageX.value = imageX.value
  dragStartImageY.value = imageY.value
}

function onTouchMove(event: { touches?: Array<{ clientX: number; clientY: number }> }) {
  const touches = Array.from(event.touches || [])
  if (touches.length >= 2) {
    if (activeGesture.value !== 'pinch' || !pinchStartDistance.value) {
      activeGesture.value = 'pinch'
      pinchStartDistance.value = touchDistance(touches)
      pinchStartZoom.value = zoom.value
    }
    const nextDistance = touchDistance(touches)
    const nextZoom = pinchStartZoom.value * (nextDistance / pinchStartDistance.value)
    setZoom(nextZoom, stageSize.value / 2, stageSize.value / 2)
    return
  }

  if (activeGesture.value !== 'drag') return
  const touch = touches[0]
  if (!touch) return
  imageX.value = Math.round(dragStartImageX.value + touch.clientX - dragStartX.value)
  imageY.value = Math.round(dragStartImageY.value + touch.clientY - dragStartY.value)
  clampPosition()
}

function onTouchEnd() {
  pinchStartDistance.value = 0
  activeGesture.value = 'none'
}

function cancel() {
  if (cropping.value) return
  emit('cancel')
}

async function confirm() {
  if (!props.src || cropping.value) return
  cropping.value = true
  let timeoutId: ReturnType<typeof setTimeout> | undefined
  try {
    const cropLeft = (stageSize.value - cropSize.value) / 2
    const cropTop = cropLeft
    const scaleX = naturalWidth.value / imageWidth.value
    const scaleY = naturalHeight.value / imageHeight.value
    const sx = Math.max(0, Math.round((cropLeft - imageX.value) * scaleX))
    const sy = Math.max(0, Math.round((cropTop - imageY.value) * scaleY))
    const sw = Math.min(naturalWidth.value - sx, Math.round(cropSize.value * scaleX))
    const sh = Math.min(naturalHeight.value - sy, Math.round(cropSize.value * scaleY))

    await nextTick()
    const componentScope = instance?.proxy
    const context = uni.createCanvasContext('avatarCropCanvas', componentScope)
    context.clearRect(0, 0, outputSize, outputSize)
    context.drawImage(props.src, sx, sy, sw, sh, 0, 0, outputSize, outputSize)
    timeoutId = setTimeout(() => {
      cropping.value = false
      uni.showToast({ title: '裁剪超时，请重试', icon: 'none' })
    }, 8000)
    context.draw(false, () => {
      uni.canvasToTempFilePath(
        {
          canvasId: 'avatarCropCanvas',
          width: outputSize,
          height: outputSize,
          destWidth: outputSize,
          destHeight: outputSize,
          fileType: 'jpg',
          quality: 0.92,
          success(result) {
            emit('cropped', result.tempFilePath)
          },
          fail() {
            uni.showToast({ title: '裁剪失败', icon: 'none' })
          },
          complete() {
            if (timeoutId) clearTimeout(timeoutId)
            cropping.value = false
          }
        },
        componentScope
      )
    })
  } catch {
    if (timeoutId) clearTimeout(timeoutId)
    cropping.value = false
    uni.showToast({ title: '裁剪失败', icon: 'none' })
  }
}
</script>

<style scoped>
.cropper-mask {
  position: fixed;
  inset: 0;
  z-index: 9999;
  padding: 48rpx 30rpx calc(48rpx + env(safe-area-inset-bottom));
  background: rgba(32, 20, 15, .72);
  display: flex;
  align-items: center;
  justify-content: center;
}

.cropper-panel {
  width: 100%;
  max-width: 690rpx;
  border-radius: 26rpx;
  background: #fffaf6;
  padding: 28rpx;
  box-shadow: 0 30rpx 80rpx rgba(35, 18, 10, .25);
}

.cropper-head,
.cropper-actions,
.cropper-tools {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 18rpx;
}

.cropper-head text {
  color: #2f1c14;
  font-size: 32rpx;
  font-weight: 950;
}

.cropper-head button,
.cropper-tools button,
.cropper-actions button {
  height: 60rpx;
  padding: 0 24rpx;
  border-radius: 999rpx;
  font-size: 25rpx;
  font-weight: 900;
  display: flex;
  align-items: center;
  justify-content: center;
}

.cropper-head button,
.cropper-tools button,
.cropper-actions .ghost {
  background: #fff0ef;
  color: #9a5b43;
}

.cropper-actions .primary {
  min-width: 210rpx;
  background: linear-gradient(135deg, #ff746d, #ef4f52);
  color: #fff;
}

.cropper-stage {
  position: relative;
  margin: 28rpx auto 0;
  border-radius: 22rpx;
  overflow: hidden;
  background: #1f1511;
}

.cropper-area {
  position: relative;
  overflow: hidden;
}

.cropper-image-wrap {
  position: absolute;
  left: 0;
  top: 0;
  will-change: transform;
}

.cropper-image {
  width: 100%;
  height: 100%;
  display: block;
}

.cropper-cover {
  position: absolute;
  inset: 0;
  background: rgba(0, 0, 0, .42);
  pointer-events: none;
}

.cropper-ring {
  position: absolute;
  border-radius: 50%;
  border: 4rpx solid #fff;
  box-shadow: 0 0 0 999px rgba(0, 0, 0, .42);
  pointer-events: none;
}

.cropper-tools {
  margin-top: 28rpx;
}

.zoom-track {
  flex: 1;
  height: 10rpx;
  border-radius: 999rpx;
  overflow: hidden;
  background: #f0ded6;
}

.zoom-bar {
  height: 100%;
  border-radius: inherit;
  background: #ef4f52;
}

.cropper-actions {
  margin-top: 26rpx;
}

.cropper-canvas {
  position: fixed;
  left: -9999px;
  top: -9999px;
  opacity: 0;
  pointer-events: none;
}
</style>
