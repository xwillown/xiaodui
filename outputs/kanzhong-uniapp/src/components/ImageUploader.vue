<template>
  <view class="uploader">
    <view class="upload-grid">
      <button class="upload" :disabled="uploading" @tap="chooseImages()">
        <text>{{ uploading ? '上传中...' : label }}</text>
      </button>
    </view>
    <view v-if="modelValue.length" class="preview">
      <view v-for="src in modelValue" :key="src" class="thumb">
        <image :src="src" mode="aspectFill" />
        <button @tap="remove(src)">×</button>
      </view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { getUploadConfig, uploadImage } from '../api/dui'
import { ApiError } from '../api/request'
import { requireLogin, toast } from '../utils/nativeData'

const props = withDefaults(defineProps<{
  modelValue: string[]
  label?: string
  kind?: string
  max?: number
}>(), {
  label: '+ 选择图片',
  kind: 'image',
  max: 6
})

const emit = defineEmits<{
  'update:modelValue': [value: string[]]
}>()

const quality = ref(50)
const uploading = ref(false)

onMounted(loadConfig)

async function loadConfig() {
  try {
    const config = await getUploadConfig()
    quality.value = Math.min(100, Math.max(1, Number(config.imageCompressionQuality || 50)))
  } catch {
    quality.value = 50
  }
}

function compressImage(filePath: string) {
  return new Promise<string>((resolve) => {
    if (typeof uni.compressImage !== 'function') return resolve(filePath)

    try {
      uni.compressImage({
        src: filePath,
        quality: quality.value,
        success: result => resolve(result.tempFilePath || filePath),
        fail: () => resolve(filePath)
      })
    } catch {
      resolve(filePath)
    }
  })
}

function chooseImages() {
  const left = Math.max(0, props.max - props.modelValue.length)
  if (!left) return toast(`最多上传 ${props.max} 张`)

  uni.chooseImage({
    count: left,
    success: async (result) => {
      uploading.value = true
      uni.showLoading({ title: '上传中' })
      try {
        const uploaded: string[] = []
        for (const filePath of result.tempFilePaths) {
          const compressedPath = await compressImage(filePath)
          const file = await uploadImage(compressedPath, { kind: props.kind, quality: quality.value })
          uploaded.push(file.url)
        }
        emit('update:modelValue', [...props.modelValue, ...uploaded].slice(0, props.max))
      } catch (error) {
        if (error instanceof ApiError && error.statusCode === 401) requireLogin()
        else toast(error instanceof ApiError && error.message ? error.message : '图片上传失败')
      } finally {
        uni.hideLoading()
        uploading.value = false
      }
    }
  })
}

function remove(src: string) {
  emit('update:modelValue', props.modelValue.filter(item => item !== src))
}
</script>

<style scoped>
:host {
  display: block;
  width: 100%;
}

.uploader {
  width: 100%;
  display: grid;
  gap: 18rpx;
  padding: 18rpx;
  border: 1rpx solid #f2d7d0;
  border-radius: 24rpx;
  background: #fffafa;
}

.upload-grid {
  display: grid;
  grid-template-columns: minmax(0, 1fr);
}

.upload {
  min-width: 0;
  height: 132rpx;
  padding: 0;
  border-radius: 20rpx;
  border: 2rpx dashed #efb5ad;
  background: #fff8f6;
  color: #ef4f52;
  display: flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
}

.upload::after {
  border: 0;
}

.upload text:first-child {
  max-width: 100%;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  font-size: 27rpx;
  font-weight: 900;
}

.preview {
  display: flex;
  flex-wrap: wrap;
  gap: 12rpx;
  padding-top: 2rpx;
}

.thumb {
  position: relative;
}

.thumb image {
  width: 136rpx;
  height: 136rpx;
  border-radius: 16rpx;
  background: #f7eee8;
}

.thumb button {
  position: absolute;
  right: -10rpx;
  top: -10rpx;
  width: 34rpx;
  height: 34rpx;
  padding: 0;
  border-radius: 50%;
  background: #2d1710;
  color: #fff;
  font-size: 24rpx;
  line-height: 34rpx;
}

.thumb button::after {
  border: 0;
}
</style>
