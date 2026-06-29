<template>
  <view class="login-page">
    <view class="login-banner">
      <image class="banner-bg" src="/static/login/invite-banner.png" mode="aspectFill" />
      <button class="back-btn" @tap="backMine()">‹</button>
      <view class="banner-copy">
        <text class="banner-kicker">看中小队</text>
        <text class="banner-title">贵宾请进</text>
        <text class="banner-sub">大家都在等待中</text>
      </view>
    </view>

    <view class="login-card">
      <view class="mode-tabs">
        <button :class="{ active: mode === 'login' }" @tap="setMode('login')">登录</button>
        <button :class="{ active: mode === 'register' }" @tap="setMode('register')">注册</button>
      </view>

      <view class="form-list">
        <view class="input-row">
          <text>用户名</text>
          <input v-model="form.phone" maxlength="32" placeholder="请输入用户名" />
        </view>
        <view class="input-row">
          <text>密码</text>
          <input v-model="form.password" password placeholder="至少 6 位" />
        </view>
        <view v-if="mode === 'register'" class="input-row">
          <text>昵称</text>
          <input v-model="form.nickname" placeholder="新用户可填" />
        </view>
        <view v-if="mode === 'register'" class="input-row">
          <text>邀请码</text>
          <input v-model="form.inviteCode" placeholder="新用户必填" />
        </view>
      </view>

      <view class="login-agreement">
        <checkbox-group class="agreement-toggle" @change="onAgreementChange($event)">
          <label class="agreement-label">
            <checkbox class="agreement-checkbox" value="agree" color="#ef4f52" />
            <text>我已阅读并同意</text>
          </label>
        </checkbox-group>
        <button class="agreement-link" @tap.stop="openAgreement('user')">《用户协议》</button>
        <button class="agreement-link" @tap.stop="openAgreement('privacy')">《隐私政策》</button>
      </view>

      <button class="login-submit" :disabled="loading" @tap="submit()">{{ loading ? '处理中...' : mode === 'login' ? '登录' : '注册' }}</button>
    </view>
  </view>
</template>

<script setup lang="ts">
import { reactive, ref } from 'vue'
import { onLoad } from '@dcloudio/uni-app'
import { login, register } from '../../api/dui'
import { ApiError, setSession } from '../../api/request'

const loading = ref(false)
const redirectUrl = ref('/pages/mine/index')
const mode = ref<'login' | 'register'>('login')
const agreementAccepted = ref(false)
const form = reactive({
  phone: '',
  password: '',
  nickname: '',
  inviteCode: ''
})

function setMode(nextMode: 'login' | 'register') {
  mode.value = nextMode
}

onLoad((query) => {
  if (query?.mode === 'register' || query?.mode === 'login') {
    mode.value = query.mode
  }
  agreementAccepted.value = query?.agreed === '1'

  if (typeof query?.redirect !== 'string') return

  const decodedRedirect = decodeURIComponent(query.redirect)
  if (decodedRedirect.startsWith('/pages/')) {
    redirectUrl.value = decodedRedirect
  }
})

async function submit() {
  if (!agreementAccepted.value) {
    uni.showToast({ title: '请先同意用户协议和隐私政策', icon: 'none' })
    return
  }
  const username = form.phone.trim()
  if (username.length < 2 || username.length > 32) {
    uni.showToast({ title: '请输入 2-32 位用户名', icon: 'none' })
    return
  }
  if (form.password.length < 6) {
    uni.showToast({ title: '密码至少 6 位', icon: 'none' })
    return
  }
  if (mode.value === 'register' && !form.inviteCode.trim()) {
    uni.showToast({ title: '请输入邀请码', icon: 'none' })
    return
  }

  loading.value = true
  try {
    const session = mode.value === 'login'
      ? await login({
        phone: username,
        password: form.password
      })
      : await register({
        phone: username,
        password: form.password,
        nickname: form.nickname,
        inviteCode: form.inviteCode
      })
    setSession(session.token, session.user)
    uni.reLaunch({ url: redirectUrl.value })
  } catch (error) {
    uni.showToast({
      title: error instanceof ApiError && error.message
        ? error.message
        : (mode.value === 'login' ? '登录失败，请检查信息' : '注册失败，请检查信息'),
      icon: 'none'
    })
  } finally {
    loading.value = false
  }
}

function onAgreementChange(event: UniHelper.CheckboxGroupOnChangeEvent) {
  agreementAccepted.value = event.detail.value.includes('agree')
}

function openAgreement(type: 'user' | 'privacy') {
  uni.navigateTo({ url: `/pages/agreement/index?type=${type}` })
}

function backMine() {
  uni.reLaunch({ url: '/pages/mine/index' })
}
</script>

<style scoped>
.login-page {
  min-height: 100vh;
  padding: 30rpx 24rpx calc(70rpx + env(safe-area-inset-bottom));
  background:
    radial-gradient(circle at 88% 0, rgba(255, 215, 199, .82), transparent 250rpx),
    radial-gradient(circle at 14% 520rpx, rgba(255, 239, 215, .58), transparent 260rpx),
    linear-gradient(180deg, #fff8f3 0%, #fffdfb 48%, #fff7f1 100%);
  color: #32180f;
}

.login-banner {
  position: relative;
  height: 260rpx;
  border-radius: 26rpx;
  overflow: hidden;
  border: 1rpx solid #f1d9cf;
  box-shadow: 0 18rpx 42rpx rgba(98, 48, 28, .1);
}

.banner-bg {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
}

.back-btn {
  position: absolute;
  left: 22rpx;
  top: 22rpx;
  z-index: 2;
  width: 74rpx;
  height: 74rpx;
  border-radius: 50%;
  border: 1rpx solid #ead7ce;
  background: rgba(255, 255, 255, .82);
  color: #3c241b;
  font-size: 54rpx;
  line-height: 66rpx;
  font-weight: 500;
}

.banner-copy {
  position: absolute;
  left: 112rpx;
  right: 34rpx;
  top: 40rpx;
  z-index: 1;
  display: flex;
  flex-direction: column;
}

.banner-kicker {
  color: #ef4f52;
  font-size: 23rpx;
  font-weight: 900;
}

.banner-title {
  margin-top: 12rpx;
  color: #3d1a0f;
  font-size: 52rpx;
  line-height: 1.06;
  font-weight: 950;
}

.banner-sub {
  margin-top: 10rpx;
  color: #75675f;
  font-size: 28rpx;
}

.login-card {
  margin-top: 28rpx;
  padding: 28rpx 28rpx 30rpx;
  border: 1rpx solid #f1d9cf;
  border-radius: 22rpx;
  background:
    radial-gradient(circle at 50% -32rpx, rgba(255, 220, 205, .82), transparent 210rpx),
    rgba(255, 255, 255, .94);
  box-shadow: 0 20rpx 50rpx rgba(98, 48, 28, .09);
  display: flex;
  flex-direction: column;
  align-items: center;
}

.mode-tabs {
  width: 100%;
  height: 74rpx;
  padding: 6rpx;
  border-radius: 999rpx;
  background: #fff4ef;
  border: 1rpx solid #f2d8ce;
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 6rpx;
}

.mode-tabs button {
  min-width: 0;
  height: 60rpx;
  padding: 0;
  border-radius: 999rpx;
  color: #8a6b5d;
  font-size: 27rpx;
  font-weight: 900;
  line-height: 60rpx;
}

.mode-tabs button.active {
  background: #fff;
  color: #ef4f52;
  box-shadow: 0 8rpx 20rpx rgba(98, 48, 28, .08);
}

.form-list {
  width: 100%;
  margin-top: 24rpx;
  display: flex;
  flex-direction: column;
  gap: 18rpx;
}

.input-row {
  height: 86rpx;
  padding: 0 24rpx;
  border-radius: 18rpx;
  border: 1rpx solid #efdcd2;
  background: #fff;
  display: grid;
  grid-template-columns: 118rpx minmax(0, 1fr);
  align-items: center;
  gap: 12rpx;
}

.input-row text {
  color: #3d281f;
  font-size: 26rpx;
  font-weight: 900;
}

.input-row input {
  min-width: 0;
  height: 82rpx;
  color: #2f1d16;
  font-size: 27rpx;
}

.login-agreement {
  width: 100%;
  margin-top: 22rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-wrap: nowrap;
  gap: 4rpx;
  color: #8b7a72;
  font-size: 21rpx;
  line-height: 1;
  white-space: nowrap;
  overflow: hidden;
}

.agreement-toggle {
  display: inline-flex;
  align-items: center;
  min-width: 0;
  min-height: 34rpx;
}

.agreement-label {
  display: inline-flex;
  align-items: center;
  gap: 4rpx;
  white-space: nowrap;
}

.agreement-checkbox {
  transform: scale(.72);
  transform-origin: center;
  margin-right: -6rpx;
  flex: 0 0 auto;
}

.agreement-check {
  width: 28rpx;
  height: 28rpx;
  margin-top: 2rpx;
  border-radius: 50%;
  border: 2rpx solid #e2c7ba;
  background: #fff;
  color: #fff;
  font-size: 20rpx;
  line-height: 28rpx;
  text-align: center;
  flex: 0 0 auto;
}

.agreement-check.checked {
  border-color: #ef4f52;
  background: #ef4f52;
}

.agreement-link {
  margin: 0;
  padding: 0 1rpx;
  border: 0;
  background: transparent;
  color: #ef4f52;
  font-size: 21rpx;
  font-weight: 850;
  line-height: 1;
  white-space: nowrap;
  flex: 0 0 auto;
}

.agreement-link::after {
  border: 0;
}

.login-submit {
  width: 100%;
  height: 84rpx;
  padding: 0;
  border-radius: 999rpx;
  font-size: 29rpx;
  font-weight: 950;
  line-height: 84rpx;
}

.login-submit {
  margin-top: 24rpx;
  background: linear-gradient(135deg, #ff6b64, #ef4f52);
  color: #fff;
  box-shadow: 0 14rpx 28rpx rgba(239, 79, 82, .2);
}

.login-submit[disabled] {
  opacity: .72;
}
</style>
