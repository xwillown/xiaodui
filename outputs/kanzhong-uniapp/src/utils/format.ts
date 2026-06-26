export function money(value?: number) {
  return `¥${Number(value || 0).toLocaleString('zh-CN', { maximumFractionDigits: 0 })}`
}

export function maskPhone(phone?: string) {
  const text = String(phone || '')
  return /^1\d{10}$/.test(text) ? `${text.slice(0, 3)} ${text.slice(3, 7)} ${text.slice(7)}` : ''
}

export function roleLabel(role?: string) {
  const labels: Record<string, string> = {
    admin: '管理员',
    captain: '队长',
    leader: '队长',
    member: '会员'
  }
  return labels[role || ''] || '会员'
}
