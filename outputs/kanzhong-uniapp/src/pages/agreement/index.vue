<template>
  <view class="agreement-page">
    <view class="topbar">
      <button class="back-btn" @tap="goBack()">‹</button>
      <view>
        <text class="title">{{ page.title }}</text>
        <text class="subtitle">{{ page.updated }}</text>
      </view>
    </view>

    <view class="content-card">
      <view v-for="section in page.sections" :key="section.heading" class="section">
        <text class="section-title">{{ section.heading }}</text>
        <text class="section-text">{{ section.body }}</text>
      </view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { onLoad } from '@dcloudio/uni-app'

const type = ref<'user' | 'privacy'>('user')

onLoad((query) => {
  type.value = query?.type === 'privacy' ? 'privacy' : 'user'
})

const pages = {
  user: {
    title: '用户协议',
    updated: '更新日期：2026年6月22日',
    sections: [
      {
        heading: '一、服务说明',
        body: '看中小队为用户提供小队加入、产品体验、真实反馈、证书进度、纪念品领取等服务。你登录或注册后，可以查看和管理与你账号相关的小队身份与活动记录。'
      },
      {
        heading: '二、账号使用',
        body: '你应使用真实、准确的信息注册和登录账号，不得冒用他人身份，不得将账号用于欺诈、刷量、恶意提交、干扰平台正常运营等行为。'
      },
      {
        heading: '三、内容提交',
        body: '你提交的反馈、图片、截图、推荐产品等内容应真实、合法，不得包含违法违规、侵权、虚假宣传、侮辱诽谤或侵犯他人隐私的信息。'
      },
      {
        heading: '四、审核与处理',
        body: '平台或队长可根据活动规则对反馈、上传记录、推荐产品、纪念品申请等内容进行审核。对于不符合规则的内容，可驳回、要求补充或限制相关权益。'
      },
      {
        heading: '五、权益说明',
        body: '贡献值、证书、榜单、纪念品等权益以页面展示和活动规则为准。平台会尽量保持信息准确，但可能因活动调整、库存变化或审核结果发生变动。'
      },
      {
        heading: '六、协议变更',
        body: '我们可能根据服务变化更新本协议。更新后会在页面展示新的版本。你继续使用服务，即视为接受更新后的协议内容。'
      }
    ]
  },
  privacy: {
    title: '隐私政策',
    updated: '更新日期：2026年6月22日',
    sections: [
      {
        heading: '一、我们收集的信息',
        body: '为完成登录、注册和小队服务，我们可能收集你的用户名、昵称、邀请码、登录状态、小队记录、反馈内容、上传图片记录、地址或纪念品领取信息。'
      },
      {
        heading: '二、信息使用目的',
        body: '我们使用这些信息用于账号识别、登录验证、小队身份展示、反馈审核、证书和贡献记录计算、纪念品领取处理、消息通知和服务安全维护。'
      },
      {
        heading: '三、信息存储与保护',
        body: '我们会采取合理的技术和管理措施保护你的个人信息，避免未经授权的访问、泄露、篡改或丢失。我们不会将你的个人信息用于与本服务无关的用途。'
      },
      {
        heading: '四、信息共享',
        body: '除为完成小队审核、活动履约、法律法规要求或获得你的授权外，我们不会向无关第三方出售、出租或公开披露你的个人信息。'
      },
      {
        heading: '五、你的权利',
        body: '你可以通过页面提供的功能查看、更新或退出登录。若你需要删除、查询或更正账号相关信息，可联系平台运营人员进行处理。'
      },
      {
        heading: '六、未成年人保护',
        body: '若你是未成年人，应在监护人同意和指导下使用本服务。我们不鼓励未成年人独立提交涉及个人身份、地址或购买凭证的信息。'
      },
      {
        heading: '七、政策更新',
        body: '我们可能根据产品功能、法律法规或运营需要更新本政策。更新后会在页面展示新的版本，建议你定期查看。'
      }
    ]
  }
}

const page = computed(() => pages[type.value])

function goBack() {
  const pages = getCurrentPages()
  if (pages.length > 1) {
    uni.navigateBack({
      delta: 1,
      fail: () => {
        uni.reLaunch({ url: '/pages/mine/index' })
      }
    })
  } else {
    uni.reLaunch({ url: '/pages/mine/index' })
  }
}
</script>

<style scoped>
.agreement-page {
  min-height: 100vh;
  padding: 30rpx 24rpx calc(70rpx + env(safe-area-inset-bottom));
  background:
    radial-gradient(circle at 88% 0, rgba(255, 215, 199, .72), transparent 250rpx),
    linear-gradient(180deg, #fff8f3 0%, #fffdfb 52%, #fff7f1 100%);
  color: #32180f;
}

.topbar {
  display: flex;
  align-items: center;
  gap: 20rpx;
  min-height: 110rpx;
}

.back-btn {
  width: 74rpx;
  height: 74rpx;
  border-radius: 50%;
  border: 1rpx solid #ead7ce;
  background: rgba(255, 255, 255, .86);
  color: #3c241b;
  font-size: 54rpx;
  line-height: 66rpx;
  flex: 0 0 auto;
}

.title {
  display: block;
  color: #3d1a0f;
  font-size: 46rpx;
  line-height: 1.1;
  font-weight: 950;
}

.subtitle {
  display: block;
  margin-top: 8rpx;
  color: #75675f;
  font-size: 24rpx;
}

.content-card {
  margin-top: 30rpx;
  padding: 30rpx 28rpx;
  border: 1rpx solid #f1d9cf;
  border-radius: 22rpx;
  background: rgba(255, 255, 255, .94);
  box-shadow: 0 18rpx 44rpx rgba(98, 48, 28, .08);
}

.section {
  padding: 26rpx 0;
  border-bottom: 1rpx solid #f3e5de;
}

.section:first-child {
  padding-top: 0;
}

.section:last-child {
  border-bottom: 0;
  padding-bottom: 0;
}

.section-title {
  display: block;
  color: #241510;
  font-size: 31rpx;
  line-height: 1.35;
  font-weight: 950;
}

.section-text {
  display: block;
  margin-top: 12rpx;
  color: #665851;
  font-size: 27rpx;
  line-height: 1.72;
}
</style>
