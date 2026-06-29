<template>
  <slot />
</template>

<script setup lang="ts">
import { onLaunch } from '@dcloudio/uni-app'
import { getBootstrap, getProducts, getTeams } from './api/dui'
import { getToken } from './api/request'
import HomePage from './pages/home/index.vue'
import TeamPage from './pages/team/index.vue'
import ProductPage from './pages/product/index.vue'
import MinePage from './pages/mine/index.vue'

const tabPageModules = [HomePage, TeamPage, ProductPage, MinePage]
const tabIconPaths = [
  '/static/tabbar/home.png',
  '/static/tabbar/home-active.png',
  '/static/tabbar/team.png',
  '/static/tabbar/team-active.png',
  '/static/tabbar/product.png',
  '/static/tabbar/product-active.png',
  '/static/tabbar/mine.png',
  '/static/tabbar/mine-active.png'
]

onLaunch(() => {
  keepTabPagesReady()
  warmTabIcons()
  warmTabData()
})

function keepTabPagesReady() {
  ;(globalThis as typeof globalThis & { __KZ_TAB_PAGE_MODULES__?: unknown }).__KZ_TAB_PAGE_MODULES__ = tabPageModules
}

function warmTabIcons() {
  // #ifdef H5
  tabIconPaths.forEach(src => {
    const image = new Image()
    image.src = `${import.meta.env.BASE_URL}${src.replace(/^\//, '')}`
  })
  // #endif

  // #ifndef H5
  tabIconPaths.forEach(src => {
    uni.getImageInfo({ src })
  })
  // #endif
}

function warmTabData() {
  const tasks = [
    getTeams(),
    getProducts()
  ]
  if (getToken()) tasks.push(getBootstrap())
  Promise.allSettled(tasks).catch(() => undefined)
}
</script>

<style>
page {
  min-height: 100%;
  background: #fff8f3;
  color: #311a12;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif;
}

view,
text,
image,
button,
scroll-view {
  box-sizing: border-box;
}

input,
textarea {
  box-sizing: border-box;
  font: inherit;
}

button,
uni-button {
  margin: 0;
  padding: 0;
  border: 0;
  background: transparent;
  line-height: 1;
  color: inherit;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  box-sizing: border-box;
  vertical-align: middle;
  white-space: nowrap;
}

button image,
uni-button image {
  flex: 0 0 auto;
  display: block;
}

button::after,
uni-button::after {
  border: 0;
}

.safe-page {
  min-height: 100vh;
  padding: 36rpx 24rpx calc(176rpx + env(safe-area-inset-bottom));
  background:
    radial-gradient(circle at 88% 24rpx, rgba(255, 202, 185, 0.7), transparent 250rpx),
    linear-gradient(180deg, #fff8f3 0%, #fffdfb 48%, #fff7f1 100%);
}

.plain-page {
  min-height: 100vh;
  width: 100%;
  overflow-x: hidden;
  padding: 28rpx 24rpx calc(72rpx + env(safe-area-inset-bottom));
  background:
    radial-gradient(circle at 84% 96rpx, rgba(255, 205, 188, .62), transparent 230rpx),
    radial-gradient(circle at 8% 420rpx, rgba(255, 238, 202, .62), transparent 250rpx),
    linear-gradient(180deg, #fff8f3, #fffdfb 52%, #fff7f1);
}

.primary-btn {
  min-height: 72rpx;
  padding: 0 30rpx;
  border-radius: 999rpx;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #ff746d, #ef4f52);
  color: #fff;
  font-size: 28rpx;
  font-weight: 900;
  box-shadow: 0 16rpx 28rpx rgba(239, 79, 82, 0.18);
}

.ghost-btn {
  min-height: 68rpx;
  padding: 0 26rpx;
  border-radius: 999rpx;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border: 1rpx solid #f2c6bd;
  background: #fff7f4;
  color: #ef4f52;
  font-size: 26rpx;
  font-weight: 850;
}

.field-input,
.field-textarea {
  width: 100%;
  border: 1rpx solid #eadbd2;
  border-radius: 22rpx;
  background: #fff;
  color: #34211a;
  font-size: 28rpx;
}

.field-input {
  height: 92rpx;
  padding: 0 24rpx;
}

.field-textarea {
  min-height: 180rpx;
  padding: 22rpx 24rpx;
  line-height: 1.55;
}
</style>
