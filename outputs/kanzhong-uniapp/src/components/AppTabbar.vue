<template>
  <view class="tabbar">
    <view
      v-for="item in items"
      :key="item.key"
      class="tab"
      :class="{ active: item.key === active }"
      @tap="go(item.key, item.path)"
    >
      <image class="tab-icon" :src="iconFor(item)" mode="aspectFit" />
      <text class="tab-label">{{ item.label }}</text>
    </view>
  </view>
</template>

<script setup lang="ts">
const props = defineProps<{
  active: 'home' | 'team' | 'product' | 'mine'
}>()

const items = [
  { key: 'home', label: '首页', path: '/pages/home/index', icon: '/static/legacy/home-assets/icons/home.svg', activeIcon: '/static/legacy/home-assets/icons/home-active.svg' },
  { key: 'team', label: '小队', path: '/pages/team/index', icon: '/static/legacy/home-assets/icons/team.svg', activeIcon: '/static/legacy/home-assets/icons/team-active.svg' },
  { key: 'product', label: '产品', path: '/pages/product/index', icon: '/static/legacy/home-assets/icons/bag.svg', activeIcon: '/static/legacy/home-assets/icons/bag-active.svg' },
  { key: 'mine', label: '我的', path: '/pages/mine/index', icon: '/static/legacy/home-assets/icons/mine.svg', activeIcon: '/static/legacy/home-assets/icons/mine-active.svg' }
] as const

function iconFor(item: (typeof items)[number]) {
  return item.key === props.active ? item.activeIcon : item.icon
}

let navigating = false

function go(key: string, path: string) {
  if (key === props.active || navigating) return
  navigating = true
  setTimeout(() => {
    navigating = false
  }, 260)
  uni.redirectTo({
    url: path
  })
}
</script>

<style scoped>
.tabbar {
  position: fixed;
  left: 0;
  right: 0;
  bottom: 0;
  z-index: 80;
  height: calc(144rpx + env(safe-area-inset-bottom));
  padding-bottom: env(safe-area-inset-bottom);
  display: flex;
  border-top: 1rpx solid #eadbd2;
  background: rgba(255, 255, 255, 0.97);
  box-shadow: 0 -10rpx 34rpx rgba(92, 45, 25, 0.07);
  transform: translateZ(0);
}

.tab {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 8rpx;
  color: #665a54;
  -webkit-tap-highlight-color: transparent;
}

.tab.active {
  color: #ef4f52;
  font-weight: 900;
}

.tab-icon {
  width: 50rpx;
  height: 50rpx;
}

.tab-label {
  font-size: 24rpx;
  line-height: 28rpx;
}
</style>
