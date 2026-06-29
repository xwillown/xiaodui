export interface CertificateStyleOption {
  value: string
  label: string
  tone: string
  subtitle: string
}

export const certificateStyles: CertificateStyleOption[] = [
  { value: 'gold-classic', label: '鎏金经典', tone: 'cert-gold-classic', subtitle: '皇冠、金线、正式授予感' },
  { value: 'rose-warm', label: '玫瑰暖光', tone: 'cert-rose-warm', subtitle: '温柔粉金，适合美妆个护' },
  { value: 'jade-fresh', label: '青玉清新', tone: 'cert-jade-fresh', subtitle: '清爽自然，适合生活好物' },
  { value: 'blue-trust', label: '蓝调信任', tone: 'cert-blue-trust', subtitle: '干净可信，适合功能产品' },
  { value: 'purple-dream', label: '紫雾梦想', tone: 'cert-purple-dream', subtitle: '柔和梦幻，适合年轻产品' },
  { value: 'red-honor', label: '红章荣誉', tone: 'cert-red-honor', subtitle: '仪式感强，适合重点活动' },
  { value: 'cream-elegant', label: '奶油雅致', tone: 'cert-cream-elegant', subtitle: '高级留白，适合品质品牌' },
  { value: 'black-gold', label: '黑金典藏', tone: 'cert-black-gold', subtitle: '强对比，适合高价值奖励' },
  { value: 'green-nature', label: '绿意自然', tone: 'cert-green-nature', subtitle: '天然舒展，适合健康环保' },
  { value: 'silver-modern', label: '银白现代', tone: 'cert-silver-modern', subtitle: '简洁科技，适合新锐产品' }
]

export function certificateStyleOf(value?: string) {
  return certificateStyles.find((item) => item.value === value) || certificateStyles[0]
}
