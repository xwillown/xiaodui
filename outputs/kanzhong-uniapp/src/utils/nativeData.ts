import type { Product, Team } from '../api/dui'

export const teamAvatars = [
  '/static/mine/images/leader-xiaofeng.png',
  '/static/mine/images/leader-najie.png',
  '/static/mine/images/leader-hongjie.png',
  '/static/legacy/switch-team-assets/images/avatar-jinge.png',
  '/static/legacy/switch-team-assets/images/avatar-pangayi.png',
  '/static/legacy/switch-team-assets/images/avatar-zhouayi.png'
]

export const productImages = [
  '/static/legacy/product-assets/images/product-main.png',
  '/static/legacy/team-assets/images/product-kettle.png',
  '/static/legacy/team-assets/images/product-cream.png',
  '/static/legacy/product-library-assets/images/product-1.png'
]

export const nativeRoutes: Record<string, string> = {
  home: '/pages/home/index',
  index: '/pages/home/index',
  team: '/pages/team/index',
  'my-teams': '/pages/team/index?tab=mine',
  'switch-team': '/pages/team/index?tab=switch',
  product: '/pages/product/index',
  products: '/pages/product/index',
  'products-list': '/pages/product/index',
  'product-library': '/pages/product/index?tab=library',
  'product-leaderboard': '/pages/product/index?tab=rank',
  feedback: '/pages/feedback/index',
  'review-feedback': '/pages/captain/index?tab=feedback',
  'recommend-product': '/pages/recommend/index',
  'review-recommendations': '/pages/captain/index?tab=recommend',
  'upload-proof': '/pages/upload/index',
  certificate: '/pages/certificates/index',
  'all-certificates': '/pages/certificates/index',
  'souvenir-claim': '/pages/souvenir/index',
  'souvenir-progress': '/pages/souvenir/index?tab=progress',
  messages: '/pages/messages/index',
  'message-list': '/pages/messages/index',
  rules: '/pages/rules/index',
  'rule-detail': '/pages/rules/index',
  captain: '/pages/captain/index',
  'captain-dashboard': '/pages/captain/index',
  'team-settings': '/pages/captain/index?tab=settings',
  'certificate-settings': '/pages/captain/index?tab=certificates',
  'souvenir-settings': '/pages/captain/index?tab=souvenirs',
  'bonus-ranking-settings': '/pages/captain/index?tab=rewards',
  login: '/pages/login/index',
  mine: '/pages/mine/index',
  identity: '/pages/mine/index',
  profile: '/pages/mine/index'
}

export const rules = [
  {
    title: '可以加入多个小队',
    summary: '你可以同时加入多个熟悉的小队，贡献、证书和排名会按小队分别计算。'
  },
  {
    title: '同一产品只归属一个小队',
    summary: '产品进入活动后会绑定负责小队，避免重复录入和重复审核。'
  },
  {
    title: '真实反馈才计入贡献',
    summary: '文字体验、实拍图、购物截图会进入审核，通过后增加贡献值。'
  },
  {
    title: '纪念品按条件领取',
    summary: '完成真实反馈和上传实拍后，可申请小队纪念品并查看物流进度。'
  }
]

export function imageForTeam(team: Team, index = 0) {
  return teamAvatars[index % teamAvatars.length]
}

export function imageForProduct(product: Product, index = 0) {
  if (product.imageUrl) return product.imageUrl
  return productImages[index % productImages.length]
}

export function goNative(key: string, fallback = '/pages/native-page/index') {
  const clean = key.replace(/\.html$/i, '').replace(/^\//, '')
  uni.navigateTo({ url: nativeRoutes[clean] || `${fallback}?key=${encodeURIComponent(clean)}` })
}

export function toast(title: string) {
  uni.showToast({ title, icon: 'none' })
}

export function requireLogin() {
  uni.navigateTo({ url: '/pages/login/index' })
}
