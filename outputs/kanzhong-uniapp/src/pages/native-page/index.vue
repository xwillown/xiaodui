<template>
  <view class="plain-page">
    <KzHeader :title="page.title" :subtitle="page.subtitle" back />
    <KzCard class="content">
      <view class="accent-line" />
      <text class="title">{{ page.title }}</text>
      <text class="desc">{{ page.desc }}</text>
      <view class="actions">
        <button class="ghost-btn" @tap="go('/pages/home/index')">回首页</button>
        <button class="primary-btn" @tap="go(page.primaryUrl)">{{ page.primaryText }}</button>
      </view>
      <view v-if="isProfilePage" class="settings-panel">
        <view>
          <text class="settings-title">账号设置</text>
          <text class="settings-desc">退出后需要重新登录才能查看小队身份。</text>
        </view>
        <button class="logout-btn" @tap="handleLogout()">退出登录</button>
      </view>
    </KzCard>
  </view>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { onLoad } from '@dcloudio/uni-app'
import KzCard from '../../components/KzCard.vue'
import KzHeader from '../../components/KzHeader.vue'
import { clearSession, getToken } from '../../api/request'

const key = ref('default')
onLoad((query) => {
  key.value = String(query?.key || 'default')
})

const pages: Record<string, { title: string; subtitle: string; desc: string; primaryText: string; primaryUrl: string }> = {
  'feedback-submit-success': {
    title: '反馈已提交',
    subtitle: '等待队长审核',
    desc: '审核通过后会增加贡献值，并推动证书和纪念品进度。',
    primaryText: '查看我的记录',
    primaryUrl: '/pages/records/index?tab=feedback'
  },
  'upload-success': {
    title: '上传记录已提交',
    subtitle: '资料已进入审核队列',
    desc: '队长会根据实拍图或购物截图确认真实使用情况。',
    primaryText: '查看上传记录',
    primaryUrl: '/pages/records/index?tab=proof'
  },
  'recommend-submit-success': {
    title: '产品推荐已提交',
    subtitle: '等待队长确认',
    desc: '通过后产品会进入小队产品库或对外展示候选。',
    primaryText: '查看推荐记录',
    primaryUrl: '/pages/records/index?tab=recommend'
  },
  'souvenir-apply-success': {
    title: '领取申请已提交',
    subtitle: '队长确认后进入发放流程',
    desc: '你可以在我的记录和消息中心查看领取进度和补充提醒。',
    primaryText: '查看领取记录',
    primaryUrl: '/pages/records/index?tab=souvenir'
  },
  profile: {
    title: '个人资料',
    subtitle: '头像、昵称和账号信息',
    desc: '个人资料已迁移到真实资料页，可以查看和保存昵称、头像等账号信息。',
    primaryText: '去编辑资料',
    primaryUrl: '/pages/profile/index'
  },
  default: {
    title: '原生页面',
    subtitle: '旧页面入口已迁移',
    desc: '该旧入口现在由 uni-app 原生页面承接，不再使用 HTML 套壳。',
    primaryText: '继续浏览',
    primaryUrl: '/pages/home/index'
  }
}

const page = computed(() => pages[key.value] || pages.default)
const isProfilePage = computed(() => key.value === 'profile')

function go(url: string) {
  uni.reLaunch({ url })
}

function handleLogout() {
  if (!getToken()) {
    uni.reLaunch({ url: '/pages/mine/index?logout=1' })
    return
  }
  uni.showModal({
    title: '退出登录',
    content: '退出后将清除当前账号登录状态，是否继续？',
    confirmText: '退出',
    confirmColor: '#ef4f52',
    success(result) {
      if (!result.confirm) return
      clearSession()
      uni.showToast({ title: '已退出登录', icon: 'none' })
      setTimeout(() => {
        uni.reLaunch({ url: '/pages/mine/index?logout=1' })
      }, 250)
    }
  })
}
</script>

<style scoped>
.content {
  position: relative;
  min-height: 390rpx;
  display: flex;
  flex-direction: column;
  gap: 18rpx;
  justify-content: center;
  background:
    radial-gradient(circle at 92% 12%, rgba(255, 205, 188, .5), transparent 140rpx),
    rgba(255,255,255,.94);
}
.accent-line { width: 82rpx; height: 10rpx; border-radius: 999rpx; background: #ef4f52; }
.title { color: #321f18; font-size: 40rpx; line-height: 1.2; font-weight: 950; }
.desc { color: #75675f; font-size: 27rpx; line-height: 1.6; }
.actions { display: grid; grid-template-columns: 1fr 1fr; gap: 14rpx; margin-top: 20rpx; }
.actions button { min-width: 0; padding: 0 16rpx; white-space: nowrap; }
.settings-panel {
  margin-top: 8rpx;
  padding: 22rpx;
  border-radius: 18rpx;
  border: 1rpx solid #f0ded6;
  background: #fffaf6;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 18rpx;
}
.settings-title,
.settings-desc {
  display: block;
}
.settings-title {
  color: #321f18;
  font-size: 29rpx;
  font-weight: 900;
}
.settings-desc {
  margin-top: 6rpx;
  color: #7d6d64;
  font-size: 23rpx;
  line-height: 1.35;
}
.logout-btn {
  width: 156rpx;
  height: 56rpx;
  padding: 0;
  border-radius: 999rpx;
  border: 1rpx solid #ffd0cc;
  background: #fff5f4;
  color: #ef4f52;
  font-size: 24rpx;
  font-weight: 850;
  display: flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
  box-sizing: border-box;
}
.logout-btn::after {
  border: 0;
}
</style>
