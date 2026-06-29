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

const legacyImageMap: Record<string, string> = {
  'product-assets/product-main.png': '/static/legacy/product-assets/images/product-main.png',
  'team-assets/product-shampoo.png': '/static/legacy/team-assets/images/product-shampoo.png',
  'team-assets/product-kettle.png': '/static/legacy/team-assets/images/product-kettle.png',
  'team-assets/product-cream.png': '/static/legacy/team-assets/images/product-cream.png',
  'team-assets/souvenir-cup.png': '/static/legacy/team-assets/images/souvenir-cup.png',
  'souvenir-claim-assets/cup.png': '/static/legacy/team-assets/images/souvenir-cup.png',
  'souvenir-claim-assets/souvenir-hero-art.png': '/static/legacy/souvenir-claim-assets/images/souvenir-hero-art.png',
  'images/avatar-1.jpg': '/static/legacy/product-assets/images/rank-1.png',
  'images/avatar-2.jpg': '/static/legacy/product-assets/images/rank-2.png',
  'images/avatar-3.jpg': '/static/legacy/product-assets/images/rank-3.png',
  'images/avatar-4.jpg': '/static/legacy/product-assets/images/rank-4.png',
  'images/avatar-5.jpg': '/static/legacy/product-assets/images/rank-5.png'
}

const apiBase = String(import.meta.env.VITE_DUI_API_BASE || '').replace(/\/$/, '')
const apiOrigin = apiBase.match(/^https?:\/\/[^/]+/)?.[0] || ''

export const nativeRoutes: Record<string, string> = {
  home: '/pages/home/index',
  index: '/pages/home/index',
  team: '/pages/team/index',
  'my-teams': '/pages/team/index?tab=joined',
  'switch-team': '/pages/team/index?tab=switch',
  product: '/pages/product/index',
  products: '/pages/product/index',
  'products-list': '/pages/product/index',
  'product-library': '/pages/product/index?tab=library',
  'product-leaderboard': '/pages/product-leaderboard/index',
  feedback: '/pages/feedback/index',
  'review-feedback': '/pages/captain/index?tab=feedback',
  'recommend-product': '/pages/recommend/index',
  'review-recommendations': '/pages/captain/index?tab=recommend',
  'upload-proof': '/pages/upload/index',
  certificate: '/pages/certificates/index',
  'all-certificates': '/pages/certificates/index',
  'souvenir-claim': '/pages/souvenir/index',
  'souvenir-progress': '/pages/records/index?tab=souvenir',
  messages: '/pages/messages/index',
  'message-list': '/pages/messages/index',
  rules: '/pages/rules/index',
  'rule-detail': '/pages/rules/index',
  captain: '/pages/captain/index',
  'captain-dashboard': '/pages/captain/index',
  'team-settings': '/pages/captain/index?tab=settings',
  'certificate-settings': '/pages/captain/index?tab=settings',
  'souvenir-settings': '/pages/captain/index?tab=souvenirs',
  'bonus-ranking-settings': '/pages/captain/index?tab=settings',
  login: '/pages/login/index',
  mine: '/pages/mine/index',
  identity: '/pages/mine/index',
  profile: '/pages/profile/index'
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
  if (product.imageUrl) return normalizeImageUrl(product.imageUrl, productImages[index % productImages.length])
  return productImages[index % productImages.length]
}

export function normalizeImageUrl(url?: string | null, fallback = '') {
  const value = String(url || '').trim()
  if (!value || ['null', 'undefined', 'none'].includes(value.toLowerCase())) return fallback
  const match = Object.entries(legacyImageMap).find(([legacyPath]) => value.includes(legacyPath))
  if (match) return match[1]
  if (/^https?:\/\//i.test(value) || value.startsWith('data:') || value.startsWith('blob:')) return value
  if (value.startsWith('/static/')) return value
  if (value.startsWith('/dui/api/uploads/')) return apiOrigin ? `${apiOrigin}${value}` : value
  if (value.startsWith('/api/uploads/')) return apiBase ? `${apiBase.replace(/\/api$/, '')}${value}` : value
  if (value.startsWith('uploads/')) return apiBase ? `${apiBase}/${value}` : value
  return value
}

export function goNative(key: string, fallback = '/pages/native-page/index') {
  const clean = key.replace(/\.html$/i, '').replace(/^\//, '')
  navigateSmart(nativeRoutes[clean] || `${fallback}?key=${encodeURIComponent(clean)}`)
}

function navigateSmart(url: string) {
  const [path, query = ''] = url.split('?')
  if (path === '/pages/team/index') {
    const tab = new URLSearchParams(query).get('tab')
    if (tab === 'switch' || tab === 'joined' || tab === 'mine') {
      uni.setStorageSync('kanzhongPendingTeamTab', tab === 'mine' ? 'joined' : tab)
    }
  }
  if (isTabPage(path)) {
    uni.switchTab({ url: path })
    return
  }
  uni.navigateTo({ url })
}

function isTabPage(path: string) {
  return ['/pages/home/index', '/pages/team/index', '/pages/product/index', '/pages/mine/index'].includes(path)
}

export function toast(title: string) {
  uni.showToast({ title, icon: 'none' })
}

export function requireLogin(redirect?: string) {
  const query = redirect ? `?redirect=${encodeURIComponent(redirect)}` : ''
  uni.redirectTo({ url: `/pages/login/index${query}` })
}
