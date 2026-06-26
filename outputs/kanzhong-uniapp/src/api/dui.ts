import { request, uploadFile } from './request'

export interface User {
  id: number
  nickname: string
  phone?: string
  avatarUrl?: string
  role?: string
  levelName?: string
  levelCode?: string
}

export interface Team {
  id: number
  name: string
  slogan?: string
  leaderUserId?: number
  bonusPool?: number
  monthlyProductLimit?: number
  memberCount?: number
  activeCount?: number
  ranking?: number
  role?: string
  contribution?: number
  activeProducts?: number
  pinned?: number
  joined?: number
}

export interface Product {
  id: number
  name: string
  subtitle?: string
  imageUrl?: string
  status?: string
  bonusPool?: number
  participants?: number
  wantCount?: number
  feedbackCount?: number
  currentTeamId?: number
  joined?: number
  wanted?: number
}

export interface Certificate {
  id: number
  title: string
  progress?: number
  requiredCount?: number
  status?: string
  issuedAt?: string
  teamName?: string
  description?: string
}

export interface SouvenirClaim {
  id: number
  status?: string
  name?: string
  imageUrl?: string
  quotaLeft?: number
  quotaTotal?: number
  description?: string
}

export interface MineSummary {
  user: User
  teams: Team[]
  certificates: Certificate[]
  claims: SouvenirClaim[]
}

export interface BootstrapData {
  user: User | null
  teams: Team[]
  products: Product[]
  certificates: Certificate[]
  souvenirs?: SouvenirClaim[]
}

export interface Message {
  id: number
  title: string
  content: string
  type?: string
  isRead?: number
  createdAt?: string
}

export interface ProductFeedback {
  id: number
  userId?: number
  productId?: number
  productName?: string
  nickname?: string
  duration?: string
  likes?: string
  dislikes?: string
  imageUrls?: string[]
  proofUrls?: string[]
  status?: string
  reviewNote?: string
  createdAt?: string
}

export interface CaptainDashboard {
  teams: Team[]
  pendingFeedback: ProductFeedback[]
  pendingRecommendations: ProductRecommendation[]
  messages: Message[]
}

export interface ProductRecommendation {
  id: number
  userId?: number
  teamId?: number
  teamName?: string
  name: string
  category?: string
  imageUrls?: string[]
  channel?: string
  referencePrice?: string
  reason?: string
  relation?: string
  status?: string
  reviewNote?: string
  createdAt?: string
}

export interface UploadConfig {
  imageCompressionQuality: number
}

export interface AdminTeam extends Team {
  leaderNickname?: string
  leaderPhone?: string
  realMemberCount?: number
  isPinned?: number
  createdAt?: string
  updatedAt?: string
}

export interface AdminUser extends User {
  status?: string
  totalContribution?: number
  teamCount?: number
  createdAt?: string
  lastLoginAt?: string
}

export interface UploadedImage {
  url: string
  originalName?: string
  mimeType?: string
  size?: number
}

export function getMineSummary() {
  return request<MineSummary>('/auth/me/summary')
}

export function getBootstrap() {
  return request<BootstrapData>('/bootstrap')
}

export function getUploadConfig() {
  return request<UploadConfig>('/upload/config')
}

export function updateUploadConfig(data: UploadConfig) {
  return request<UploadConfig>('/upload/config', {
    method: 'PATCH',
    data
  })
}

export function uploadImage(filePath: string, formData: Record<string, unknown> = {}) {
  return uploadFile<UploadedImage>('/uploads/images', filePath, formData)
}

export function getTeams() {
  return request<Team[]>('/teams')
}

export function joinTeam(id: number) {
  return request<{ joined: boolean; teamId: number }>(`/teams/${id}/join`, { method: 'POST' })
}

export function leaveTeam(id: number) {
  return request<{ joined: boolean; teamId: number }>(`/teams/${id}/join`, { method: 'DELETE' })
}

export function getAdminTeams(keyword = '') {
  const query = keyword ? `?keyword=${encodeURIComponent(keyword)}` : ''
  return request<AdminTeam[]>(`/admin/teams${query}`)
}

export function createAdminTeam(data: Partial<AdminTeam>) {
  return request<AdminTeam>('/admin/teams', {
    method: 'POST',
    data
  })
}

export function updateAdminTeam(id: number, data: Partial<AdminTeam>) {
  return request<AdminTeam>(`/admin/teams/${id}`, {
    method: 'PATCH',
    data
  })
}

export function deleteAdminTeam(id: number) {
  return request<{ deleted: boolean; teamId: number }>(`/admin/teams/${id}`, {
    method: 'DELETE'
  })
}

export function setAdminTeamLeader(id: number, leaderUserId: number | null) {
  return request<{ teamId: number; leaderUserId: number | null }>(`/admin/teams/${id}/leader`, {
    method: 'PATCH',
    data: { leaderUserId }
  })
}

export function getAdminUsers(keyword = '') {
  const query = keyword ? `?keyword=${encodeURIComponent(keyword)}` : ''
  return request<AdminUser[]>(`/admin/users${query}`)
}

export function getProducts() {
  return request<Product[]>('/products')
}

export function getProductDetail(id: number) {
  return request<Product>(`/products/${id}`)
}

export function joinProduct(id: number, intent: 'want' | 'join' = 'join') {
  return request<{ productId: number; intent: string }>(`/products/${id}/join`, {
    method: 'POST',
    data: { intent }
  })
}

export function submitProductRecommendation(data: Partial<ProductRecommendation>) {
  return request<ProductRecommendation>('/product-recommendations', {
    method: 'POST',
    data
  })
}

export function submitFeedback(data: {
  productId: number
  duration?: string
  likes?: string
  dislikes?: string
  imageUrls?: string[]
  proofUrls?: string[]
}) {
  return request<ProductFeedback>('/product-feedback', {
    method: 'POST',
    data
  })
}

export function uploadProofRecord(data: {
  productId?: number
  kind?: string
  imageUrls?: string[]
  note?: string
}) {
  return request<{ id: number; imageUrls: string[] }>('/proof-uploads', {
    method: 'POST',
    data
  })
}

export function reviewFeedback(id: number, action: 'approved' | 'rejected' | 'supplement', note?: string) {
  return request<ProductFeedback>(`/product-feedback/${id}/review`, {
    method: 'POST',
    data: { action, note }
  })
}

export function reviewRecommendation(id: number, action: 'approved' | 'rejected' | 'supplement', note?: string) {
  return request<ProductRecommendation>(`/product-recommendations/${id}/review`, {
    method: 'POST',
    data: { action, note }
  })
}

export function getCertificates() {
  return request<Certificate[]>('/certificates')
}

export function getCertificateDetail(id: number) {
  return request<Certificate>(`/certificates/${id}`)
}

export function getSouvenirCurrent() {
  return request<SouvenirClaim | null>('/souvenir/current')
}

export function submitSouvenirClaim(data: { souvenirId: number; addressId: number }) {
  return request<{ id: number; status: string }>('/souvenir/claims', {
    method: 'POST',
    data
  })
}

export function getMessages() {
  return request<Message[]>('/messages')
}

export function getMessageDetail(id: number) {
  return request<Message>(`/messages/${id}`)
}

export function markMessageRead(id: number) {
  return request<Message>(`/messages/${id}/read`, { method: 'PATCH' })
}

export function getCaptainDashboard() {
  return request<CaptainDashboard>('/captain/dashboard')
}

export function updateTeamSettings(id: number, data: Partial<Team>) {
  return request<Team>(`/captain/teams/${id}/settings`, {
    method: 'PATCH',
    data
  })
}

export function updateRewardSettings(id: number, data: { bonusPool?: number; monthlyProductLimit?: number }) {
  return request<Team>(`/captain/teams/${id}/rewards`, {
    method: 'PATCH',
    data
  })
}

export function loginOrRegister(data: {
  phone: string
  password: string
  nickname?: string
  inviteCode?: string
}) {
  return request<{ token: string; user: User }>('/auth/login-or-register', {
    method: 'POST',
    data
  })
}
