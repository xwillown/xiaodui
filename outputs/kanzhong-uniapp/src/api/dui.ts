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
  avatarUrl?: string
  captainPhotoUrl?: string
  slogan?: string
  leaderUserId?: number | null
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

export interface TeamLeaderboard {
  team: Team
  leaderboard: Array<{
    userId: number
    nickname: string
    avatarUrl?: string
    role?: string
    contribution: number
    activeProducts: number
    ranking: number
  }>
  myRank: {
    ranking: number
    contribution: number
    activeProducts: number
  }
}

export interface Product {
  id: number
  name: string
  subtitle?: string
  brandName?: string
  brandLogoUrl?: string
  introduction?: string
  sourceUrl?: string
  certificateStyle?: string
  certificateAvatarEnabled?: number | boolean
  certificateCaptainPhotoId?: number | null
  certificateCaptainPhotoUrl?: string
  imageUrl?: string
  status?: string
  isFeatured?: number | boolean
  createdAt?: string
  bonusPool?: number
  participants?: number
  wantCount?: number
  feedbackCount?: number
  currentTeamId?: number
  teamName?: string
  teamAvatarUrl?: string
  joined?: number
  wanted?: number
}

export interface ProductPreview {
  sourceUrl: string
  name?: string
  subtitle?: string
  brandName?: string
  brandLogoUrl?: string
  introduction?: string
  imageUrl?: string
  price?: string
  confidence?: string
}

export interface AppRule {
  title: string
  summary: string
}

export interface ProductInsights {
  priceVotes: Array<{ option: string; votes: number }>
  myPriceVote?: string
  leaderboard: Array<{
    userId: number
    nickname: string
    avatarUrl?: string
    score: number
    ranking: number
  }>
  myRank: {
    ranking: number
    score: number
  }
}

export interface ProductLeaderboard {
  product: Product
  leaderboard: Array<{
    userId: number
    nickname: string
    avatarUrl?: string
    score: number
    ranking: number
    approvedFeedbackCount?: number
    approvedProofCount?: number
  }>
  myRank: {
    ranking: number
    score: number
  }
}

export interface Certificate {
  id: number
  title: string
  certificateNo?: string
  version?: number
  recipientName?: string
  awardTitle?: string
  categoryText?: string
  sourceType?: string
  sourceId?: number
  progress?: number
  requiredCount?: number
  status?: string
  issuedAt?: string
  teamName?: string
  productName?: string
  sourceProductId?: number
  certificateStyle?: string
  certificateAvatarEnabled?: number | boolean
  personalPhotoUrl?: string
  captainPhotoUrl?: string
  description?: string
}

export interface SouvenirClaim {
  id: number
  teamId?: number
  teamName?: string
  status?: string
  name?: string
  imageUrl?: string
  quotaLeft?: number
  quotaTotal?: number
  description?: string
  claimCount?: number
}

export interface CaptainSouvenirClaim {
  id: number
  userId: number
  souvenirId: number
  addressId: number
  status: string
  createdAt?: string
  updatedAt?: string
  souvenirName: string
  souvenirImageUrl?: string
  teamId: number
  teamName: string
  nickname?: string
  username?: string
  receiverName: string
  receiverPhone: string
  province?: string
  city?: string
  district?: string
  detail: string
  label?: string
}

export interface Address {
  id: number
  receiverName: string
  phone: string
  province?: string
  city?: string
  district?: string
  detail: string
  poiName?: string
  label?: string
  isDefault?: number
}

export interface SouvenirRequirement {
  key: string
  label: string
  met: boolean
  actionText?: string
  actionUrl?: string
}

export interface SouvenirEligibility {
  souvenir: SouvenirClaim | null
  eligible: boolean
  requirements: SouvenirRequirement[]
  defaultAddressId?: number | null
  defaultAddress?: Address | null
  claim?: {
    id: number
    status: string
  } | null
}

export interface MineSummary {
  user: User
  teams: Team[]
  certificates: Certificate[]
  claims: SouvenirClaim[]
}

export interface MineRecords {
  feedback: ProductFeedback[]
  proofUploads: ProofUpload[]
  recommendations: ProductRecommendation[]
  souvenirClaims: Array<{
    id: number
    status: string
    createdAt?: string
    updatedAt?: string
    souvenirId: number
    souvenirName: string
    teamId: number
    teamName: string
    receiverName?: string
    receiverPhone?: string
    province?: string
    city?: string
    district?: string
    detail?: string
  }>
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

export interface UnreadMessageCount {
  unreadCount: number
}

export interface ProductFeedback {
  id: number
  userId?: number
  productId?: number
  productName?: string
  teamId?: number
  teamName?: string
  nickname?: string
  username?: string
  duration?: string
  likes?: string
  dislikes?: string
  imageUrls?: string[] | string
  proofUrls?: string[] | string
  status?: string
  reviewNote?: string
  createdAt?: string
}

export interface ProofUpload {
  id: number
  userId?: number
  productId?: number
  kind?: string
  imageUrls?: string[] | string
  note?: string
  status?: string
  reviewNote?: string
  createdAt?: string
  reviewedAt?: string
  nickname?: string
  username?: string
  productName?: string
  teamId?: number
  teamName?: string
}

export interface CaptainDashboard {
  teams: Team[]
  pendingFeedback: ProductFeedback[]
  pendingRecommendations: ProductRecommendation[]
  pendingProofUploads: ProofUpload[]
  pendingSouvenirClaims: CaptainSouvenirClaim[]
  messages: Message[]
}

export interface ProductRecommendation {
  id: number
  userId?: number
  teamId?: number
  teamName?: string
  nickname?: string
  username?: string
  name: string
  category?: string
  imageUrls?: string[] | string
  channel?: string
  referencePrice?: string
  reason?: string
  relation?: string
  status?: string
  reviewNote?: string
  createdProductId?: number
  createdAt?: string
}

export interface UploadConfig {
  imageCompressionQuality: number
}

export interface MemberLevel {
  id: number
  code: string
  name: string
  minPoints?: number
  benefits?: unknown
}

export interface AdminTeam extends Team {
  leaderNickname?: string
  leaderPhone?: string
  realMemberCount?: number
  isPinned?: number | boolean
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

export interface InviteCode {
  id: number
  code: string
  role: string
  memberLevelId?: number
  levelName?: string
  teamId?: number
  teamName?: string
  maxUses: number
  usedCount: number
  status: string
  expiresAt?: string
  note?: string
  createdAt?: string
}

export interface UploadedImage {
  url: string
  originalName?: string
  mimeType?: string
  size?: number
}

export interface CaptainPhoto {
  id: number
  photoUrl: string
  isPrimary?: number | boolean
  status?: string
  createdAt?: string
}

export function getMineSummary() {
  return request<MineSummary>('/auth/me/summary')
}

export function updateMyProfile(data: { nickname: string; avatarUrl?: string }) {
  return request<User>('/auth/me', {
    method: 'PATCH',
    data
  })
}

export function getMineRecords() {
  return request<MineRecords>('/auth/me/records')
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

export function updateCertificatePersonalPhoto(id: number, photoUrl: string) {
  return request<Certificate>(`/certificates/${id}/personal-photo`, {
    method: 'PATCH',
    data: { photoUrl }
  })
}

export function getCaptainPhotos() {
  return request<CaptainPhoto[]>('/captain/photos')
}

export function createCaptainPhoto(photoUrl: string, isPrimary = false) {
  return request<CaptainPhoto>('/captain/photos', {
    method: 'POST',
    data: { photoUrl, isPrimary }
  })
}

export function updateCaptainPhoto(id: number, data: { isPrimary?: boolean }) {
  return request<CaptainPhoto>(`/captain/photos/${id}`, {
    method: 'PATCH',
    data
  })
}

export function deleteCaptainPhoto(id: number) {
  return request<{ deleted: boolean; id: number }>(`/captain/photos/${id}`, {
    method: 'DELETE'
  })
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

export function getTeamLeaderboard(id: number) {
  return request<TeamLeaderboard>(`/teams/${id}/leaderboard`)
}

function pickValue<T = unknown>(source: Record<string, unknown>, keys: string[], fallback?: T) {
  for (const key of keys) {
    const value = source[key]
    if (value !== undefined && value !== null && value !== '') return value as T
  }
  return fallback as T
}

function normalizeAdminTeam(raw: AdminTeam | Record<string, unknown>): AdminTeam {
  const source = raw as Record<string, unknown>
  const memberCount = Number(pickValue(source, ['memberCount', 'member_count'], 0))
  const realMemberCount = Number(pickValue(source, ['realMemberCount', 'real_member_count'], memberCount))
  const bonusPool = Number(pickValue(source, ['bonusPool', 'bonus_pool'], 0))
  const monthlyProductLimit = Number(pickValue(source, ['monthlyProductLimit', 'monthly_product_limit'], 10))

  return {
    ...(raw as AdminTeam),
    id: Number(pickValue(source, ['id', 'teamId', 'team_id'], 0)),
    name: String(pickValue(source, ['name', 'teamName', 'team_name'], '') || ''),
    avatarUrl: String(pickValue(source, ['avatarUrl', 'avatar_url'], '') || ''),
    slogan: String(pickValue(source, ['slogan', 'summary'], '') || ''),
    leaderUserId: pickValue(source, ['leaderUserId', 'leader_user_id'], null) as number | null,
    leaderNickname: String(pickValue(source, ['leaderNickname', 'leader_nickname'], '') || ''),
    leaderPhone: String(pickValue(source, ['leaderPhone', 'leader_phone'], '') || ''),
    bonusPool: Number.isFinite(bonusPool) ? bonusPool : 0,
    monthlyProductLimit: Number.isFinite(monthlyProductLimit) ? monthlyProductLimit : 10,
    memberCount: Number.isFinite(memberCount) ? memberCount : 0,
    realMemberCount: Number.isFinite(realMemberCount) ? realMemberCount : memberCount,
    activeCount: Number(pickValue(source, ['activeCount', 'active_count'], 0)),
    ranking: Number(pickValue(source, ['ranking'], 0)),
    isPinned: pickValue(source, ['isPinned', 'is_pinned'], 0) as number | boolean
  }
}

export function getAdminTeams(keyword = '') {
  const query = keyword ? `?keyword=${encodeURIComponent(keyword)}` : ''
  return request<AdminTeam[]>(`/admin/teams${query}`).then(rows => rows.map(normalizeAdminTeam))
}

export function getAdminTeam(id: number) {
  return request<AdminTeam>(`/admin/teams/${id}`).then(normalizeAdminTeam)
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

export function updateAdminUserClassification(id: number, data: { role: string; levelCode: string; status: string }) {
  return request<AdminUser>(`/admin/users/${id}/classification`, {
    method: 'PATCH',
    data
  })
}

export function getMemberLevels() {
  return request<MemberLevel[]>('/member-levels')
}

export function getInviteCodes(limit = 100) {
  return request<InviteCode[]>(`/admin/invite-codes?limit=${encodeURIComponent(String(limit))}`)
}

export function createInviteCode(data: { code?: string; role: string; levelCode?: string; teamId?: number | null; maxUses?: number; note?: string }) {
  return request<InviteCode>('/admin/invite-codes', {
    method: 'POST',
    data
  })
}

export function updateInviteCodeStatus(id: number, status: 'active' | 'disabled') {
  return request<InviteCode>(`/admin/invite-codes/${id}/status`, {
    method: 'PATCH',
    data: { status }
  })
}

export function getRules() {
  return request<AppRule[]>('/rules')
}

export function getAdminRules() {
  return request<{ rules: AppRule[]; updatedAt?: string | null }>('/admin/rules')
}

export function updateAdminRules(rules: AppRule[]) {
  return request<{ rules: AppRule[] }>('/admin/rules', {
    method: 'PATCH',
    data: { rules }
  })
}

export function getAdminProducts(keyword = '') {
  const query = keyword ? `?keyword=${encodeURIComponent(keyword)}` : ''
  return request<Product[]>(`/admin/products${query}`)
}

export function previewAdminProduct(source: string) {
  return request<ProductPreview>('/admin/products/preview', {
    method: 'POST',
    data: { source }
  })
}

export function createAdminProduct(data: Partial<Product>) {
  return request<Product>('/admin/products', {
    method: 'POST',
    data
  })
}

export function updateAdminProduct(id: number, data: Partial<Product>) {
  return request<Product>(`/admin/products/${id}`, {
    method: 'PATCH',
    data
  })
}

export function deleteAdminProduct(id: number) {
  return request<{ deleted: boolean; productId: number }>(`/admin/products/${id}`, {
    method: 'DELETE'
  })
}

export function getAdminSouvenirs(keyword = '') {
  const query = keyword ? `?keyword=${encodeURIComponent(keyword)}` : ''
  return request<SouvenirClaim[]>(`/admin/souvenirs${query}`)
}

export function createAdminSouvenir(data: Partial<SouvenirClaim>) {
  return request<SouvenirClaim>('/admin/souvenirs', {
    method: 'POST',
    data
  })
}

export function updateAdminSouvenir(id: number, data: Partial<SouvenirClaim>) {
  return request<SouvenirClaim>(`/admin/souvenirs/${id}`, {
    method: 'PATCH',
    data
  })
}

export function deleteAdminSouvenir(id: number) {
  return request<{ deleted: boolean; souvenirId: number }>(`/admin/souvenirs/${id}`, {
    method: 'DELETE'
  })
}

export function getProducts() {
  return request<Product[]>('/products')
}

export function getProductDetail(id: number) {
  return request<Product>(`/products/${id}`)
}

export function getProductInsights(id: number) {
  return request<ProductInsights>(`/products/${id}/insights`)
}

export function getProductLeaderboard(id: number) {
  return request<ProductLeaderboard>(`/products/${id}/leaderboard`)
}

export function joinProduct(id: number, intent: 'want' | 'join' = 'join') {
  return request<{ productId: number; intent: string }>(`/products/${id}/join`, {
    method: 'POST',
    data: { intent }
  })
}

export function voteProductPrice(id: number, option: string) {
  return request<ProductInsights>(`/products/${id}/price-vote`, {
    method: 'POST',
    data: { option }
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
  productId: number
  kind?: string
  imageUrls?: string[]
  note?: string
}) {
  return request<{ id: number; imageUrls: string[] }>('/proof-uploads', {
    method: 'POST',
    data
  })
}

export function reviewProofUpload(id: number, action: 'approved' | 'rejected' | 'supplement', note?: string) {
  return request<ProofUpload>(`/proof-uploads/${id}/review`, {
    method: 'POST',
    data: { action, note }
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

export function verifyCertificate(certificateNo: string) {
  return request<Certificate>(`/certificates/verify/${encodeURIComponent(certificateNo)}`)
}

export function getSouvenirCurrent(teamId?: number) {
  const query = teamId ? `?teamId=${encodeURIComponent(String(teamId))}` : ''
  return request<SouvenirClaim | null>(`/souvenir/current${query}`)
}

export function getSouvenirEligibility(souvenirId?: number) {
  const query = souvenirId ? `?souvenirId=${souvenirId}` : ''
  return request<SouvenirEligibility>(`/souvenir/eligibility${query}`)
}

export function createAddress(data: Partial<Address> & { receiverName: string; phone: string; detail: string; isDefault?: boolean }) {
  return request<{ id: number }>('/addresses', {
    method: 'POST',
    data
  })
}

export function updateAddress(id: number, data: Partial<Address> & { receiverName: string; phone: string; detail: string; isDefault?: boolean }) {
  return request<Address>(`/addresses/${id}`, {
    method: 'PATCH',
    data
  })
}

export function submitSouvenirClaim(data: { souvenirId: number; addressId?: number }) {
  return request<{ id: number; status: string }>('/souvenir/claims', {
    method: 'POST',
    data
  })
}

export function getMessages() {
  return request<Message[]>('/messages')
}

export function getUnreadMessageCount() {
  return request<UnreadMessageCount>('/messages/unread-count')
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

export function getCaptainSouvenirClaims() {
  return request<CaptainSouvenirClaim[]>('/captain/souvenir-claims')
}

export function reviewSouvenirClaim(id: number, action: 'approved' | 'rejected' | 'shipped') {
  return request<CaptainSouvenirClaim>(`/captain/souvenir-claims/${id}/review`, {
    method: 'POST',
    data: { action }
  })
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

export function login(data: {
  phone: string
  password: string
}) {
  return request<{ token: string; user: User }>('/auth/login', {
    method: 'POST',
    data
  })
}

export function register(data: {
  phone: string
  password: string
  nickname?: string
  inviteCode: string
}) {
  return request<{ token: string; user: User }>('/auth/register', {
    method: 'POST',
    data
  })
}
