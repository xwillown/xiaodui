<template>
  <view class="admin-page">
    <KzHeader title="管理后台" :subtitle="canManageSystem ? '产品、小队、纪念品、规则和用户权限' : '对外展示产品与纪念品（队长）'" back />

    <view class="admin-tabs">
      <view v-if="canManageSystem" class="admin-tab" data-admin-tab="teams" :class="{ active: adminTab === 'teams' }" @tap="setAdminTab('teams')" @click="setAdminTab('teams')">小队</view>
      <view class="admin-tab" data-admin-tab="products" :class="{ active: adminTab === 'products' }" @tap="setAdminTab('products')" @click="setAdminTab('products')">对外展示产品</view>
      <view v-if="canManageSystem || canManageTeam" class="admin-tab" data-admin-tab="souvenirs" :class="{ active: adminTab === 'souvenirs' }" @tap="setAdminTab('souvenirs')" @click="setAdminTab('souvenirs')">纪念品</view>
      <view v-if="canManageSystem" class="admin-tab" data-admin-tab="rules" :class="{ active: adminTab === 'rules' }" @tap="setAdminTab('rules')" @click="setAdminTab('rules')">规则</view>
      <view v-if="canManageSystem" class="admin-tab" data-admin-tab="invites" :class="{ active: adminTab === 'invites' }" @tap="setAdminTab('invites')" @click="setAdminTab('invites')">邀请码</view>
      <view v-if="canManageSystem" class="admin-tab" data-admin-tab="users" :class="{ active: adminTab === 'users' }" @tap="setAdminTab('users')" @click="setAdminTab('users')">用户权限</view>
    </view>

    <view v-if="forbidden" class="panel permission-panel">
      <text class="permission-title">暂无管理权限</text>
      <text class="permission-desc">当前账号不能维护该管理模块。</text>
      <button class="primary-btn submit" @tap="goHome()">返回我的</button>
    </view>

    <block v-else-if="adminTab === 'teams'">
    <view class="search-card">
      <input v-model="keyword" class="search-input" placeholder="搜索小队名称、口号、队长用户名" confirm-type="search" @confirm="load()" />
      <button class="search-btn" @tap="load()">搜索</button>
    </view>

    <view v-if="showCreateTeamForm" class="panel">
      <view class="panel-head">
        <text>添加小队</text>
        <button class="plain-btn" @tap="hideCreateTeamForm()">收起</button>
      </view>

      <view class="field">
        <text>小队名称</text>
        <input v-model="form.name" placeholder="例如：娜姐严选小队" />
      </view>
      <view class="field">
        <text>小队口号</text>
        <input v-model="form.slogan" placeholder="一句话说明这个小队" />
      </view>
      <view class="field">
        <text>小队头像</text>
        <view class="team-avatar-editor">
          <image class="team-avatar-preview" :src="teamAvatarPreview" mode="aspectFill" />
          <view class="team-avatar-actions">
            <button class="soft-btn" :disabled="uploadingTeamAvatar" @tap="chooseTeamAvatar()">{{ uploadingTeamAvatar ? '上传中' : '上传头像' }}</button>
            <button v-if="form.avatarUrl" class="plain-btn" @tap="form.avatarUrl = ''">清除头像</button>
          </view>
        </view>
      </view>
      <view class="form-grid">
        <view class="field">
          <text>本月奖金</text>
          <input v-model="form.bonusPool" type="number" placeholder="5000" />
        </view>
        <view class="field">
          <text>对外展示上限</text>
          <input v-model="form.monthlyProductLimit" type="number" min="1" max="10" inputmode="numeric" placeholder="10（最多10）" />
        </view>
      </view>
      <view class="form-grid">
        <view class="field">
          <text>队长用户 ID</text>
          <input v-model="form.leaderUserId" type="number" placeholder="可先不填" />
        </view>
        <view class="field">
          <text>置顶展示</text>
          <switch :checked="form.isPinned" color="#ef4f52" @change="form.isPinned = Boolean($event.detail.value)" />
        </view>
      </view>

      <button class="primary-btn submit" :disabled="saving" @tap="saveTeam()">
        {{ saving ? '保存中' : '添加小队' }}
      </button>
    </view>

    <view v-if="showCreateTeamForm" class="leader-panel">
      <view class="panel-head">
        <text>选择队长</text>
        <button class="plain-btn" @tap="loadUsers()">查找用户</button>
      </view>
      <input v-model="userKeyword" class="search-input" placeholder="输入昵称或用户名搜索用户" confirm-type="search" @confirm="loadUsers()" />
      <scroll-view scroll-x class="user-scroll" show-scrollbar="false">
        <view class="user-track">
          <button v-for="user in users" :key="user.id" class="user-chip" @tap="pickLeader(user)">
            <text class="user-chip-avatar">{{ userInitial(user) }}</text>
            <view class="user-chip-copy">
              <text class="user-chip-name">{{ user.nickname || `用户${user.id}` }}</text>
              <text class="user-chip-id">ID {{ user.id }}</text>
            </view>
          </button>
        </view>
      </scroll-view>
    </view>

    <view class="list-head team-list-head">
      <view class="list-title-copy">
        <text>小队列表</text>
        <text>{{ teams.length }} 个</text>
      </view>
      <button v-if="!showCreateTeamForm" class="plain-btn add-team-entry" @tap="openCreateTeamForm()">添加小队</button>
    </view>

    <view class="team-list">
      <view v-for="team in teams" :key="team.id" class="team-row admin-team-row">
        <view class="team-main">
          <image class="team-row-avatar" :src="teamAvatar(team)" mode="aspectFill" />
          <view class="team-copy">
            <view class="team-title-line">
              <text class="team-title">{{ team.name }}</text>
              <text v-if="team.isPinned" class="pin">置顶</text>
            </view>
            <text class="team-slogan">{{ team.slogan || '暂无口号' }}</text>
            <view class="team-meta">
              <text>{{ Number(team.realMemberCount ?? team.memberCount ?? 0) }} 人加入</text>
              <text>奖金 ¥{{ Number(team.bonusPool || 0).toLocaleString() }}</text>
              <text>队长：{{ team.leaderNickname || '未设置' }}</text>
            </view>
          </view>
        </view>

        <view class="row-actions team-manage-actions">
          <button class="soft-btn edit-btn" @tap="editTeamById(team.id)">编辑小队</button>
          <button class="danger-btn" @tap.stop="removeTeam(team)">删除</button>
        </view>
      </view>
    </view>
    </block>

    <block v-else-if="adminTab === 'products'">
      <view class="search-card">
        <input v-model="productKeyword" class="search-input" placeholder="搜索产品名称、小队名称" confirm-type="search" @confirm="loadProducts()" />
        <button class="search-btn" @tap="loadProducts()">搜索</button>
      </view>

      <view class="list-head product-list-head">
        <view class="list-title-copy">
          <text>产品列表</text>
          <text v-if="!canManageSystem && captainPrimaryTeamId">{{ captainTeamLimitLabel(captainPrimaryTeamId) }}</text>
        </view>
        <button class="plain-btn add-team-entry" @tap="createProduct()">添加产品</button>
      </view>
      <view class="list-head product-limit-head">
        <text v-if="canManageTeam && !canManageSystem">
          <template v-if="captainPrimaryTeamId">
            {{ captainTeamLabel(captainPrimaryTeamId) }} {{ captainTeamLimitLabel(captainPrimaryTeamId) }}
          </template>
          <template v-else>
            对外展示产品 — 请选择目标小队
          </template>
        </text>
        <text v-else>{{ products.length }} 个</text>
      </view>
      <view class="team-list">
        <view v-for="product in products" :key="product.id" class="team-row product-row">
          <view class="team-copy product-copy">
            <view class="team-title-line">
              <text class="team-title product-title">{{ product.name }}</text>
              <text class="pin">{{ productStatusLabel(product.status || 'collecting') }}</text>
            </view>
            <text class="team-slogan">{{ product.subtitle || product.teamName || '暂无说明' }}</text>
            <view class="team-meta">
              <text>奖金 ¥{{ Number(product.bonusPool || 0).toLocaleString() }}</text>
            <text>小队：{{ product.teamName || product.currentTeamId || '未绑定' }}</text>
            <text>{{ isFeaturedProduct(product) ? '对外展示' : '未展示' }}</text>
              <text>反馈 {{ Number(product.feedbackCount || 0) }}</text>
            </view>
          </view>
          <view class="row-actions product-actions">
            <button class="soft-btn preview-btn" @tap="previewProductCertificate(product)">预览证书</button>
            <button class="soft-btn" @tap="toggleProductFeatured(product)">{{ isFeaturedProduct(product) ? '取消展示' : '对外展示' }}</button>
            <button class="soft-btn" @tap="editProduct(product)">编辑</button>
            <button class="danger-btn" @tap="removeProduct(product)">删除</button>
          </view>
        </view>
      </view>
    </block>

    <block v-else-if="adminTab === 'souvenirs'">
      <view class="search-card">
        <input v-model="souvenirKeyword" class="search-input" placeholder="搜索纪念品名称、小队名称" confirm-type="search" @confirm="loadSouvenirs()" />
        <button class="search-btn" @tap="loadSouvenirs()">搜索</button>
      </view>

      <view class="panel">
        <view class="panel-head">
          <text>{{ editingSouvenirId ? '编辑纪念品' : '添加纪念品' }}</text>
          <button v-if="editingSouvenirId" class="plain-btn" @tap="resetSouvenirForm()">取消编辑</button>
        </view>
        <view class="field">
          <text>纪念品名称</text>
          <input v-model="souvenirForm.name" placeholder="例如：小凤暖心纪念杯" />
        </view>
        <view class="field">
          <text>图片地址</text>
          <input v-model="souvenirForm.imageUrl" placeholder="可填 /static/... 或 https://..." />
        </view>
        <view class="form-grid">
          <view class="field">
            <text>绑定小队 ID</text>
            <input v-model="souvenirForm.teamId" type="number" placeholder="必填" />
          </view>
          <view class="field">
            <text>总名额</text>
            <input v-model="souvenirForm.quotaTotal" type="number" placeholder="30" />
          </view>
        </view>
        <view class="form-grid">
          <view class="field">
            <text>剩余名额</text>
            <input v-model="souvenirForm.quotaLeft" type="number" placeholder="默认等于总名额" />
          </view>
          <view class="field">
            <text>小队参考</text>
            <input disabled :value="teams.slice(0, 3).map(item => `${item.id}:${item.name}`).join(' / ')" placeholder="先加载小队" />
          </view>
        </view>
        <view class="field">
          <text>展示状态</text>
          <view class="segmented">
            <button :class="{ active: souvenirForm.status === 'active' }" @tap="souvenirForm.status = 'active'">启用</button>
            <button :class="{ active: souvenirForm.status === 'disabled' }" @tap="souvenirForm.status = 'disabled'">停用</button>
          </view>
        </view>
        <view class="field">
          <text>领取说明</text>
          <textarea v-model="souvenirForm.description" maxlength="255" placeholder="例如：完成真实反馈，领取专属纪念品" />
        </view>
        <button class="primary-btn submit" :disabled="savingSouvenir" @tap="saveSouvenir()">
          {{ savingSouvenir ? '保存中' : editingSouvenirId ? '保存纪念品' : '添加纪念品' }}
        </button>
      </view>

      <view class="list-head">
        <text>纪念品列表</text>
        <text>{{ souvenirs.length }} 个</text>
      </view>
      <view class="team-list">
        <view v-for="souvenir in souvenirs" :key="souvenir.id" class="team-row">
          <view class="team-copy">
            <view class="team-title-line">
              <text class="team-title">{{ souvenir.name }}</text>
              <text class="pin">{{ souvenirStatusLabel(souvenir.status || 'active') }}</text>
              <text class="pin">剩 {{ Number(souvenir.quotaLeft || 0) }}/{{ Number(souvenir.quotaTotal || 0) }}</text>
            </view>
            <text class="team-slogan">{{ souvenir.description || '暂无领取说明' }}</text>
            <view class="team-meta">
              <text>小队：{{ souvenir.teamName || souvenir.teamId || '未绑定' }}</text>
              <text>领取 {{ Number(souvenir.claimCount || 0) }}</text>
              <text>ID {{ souvenir.id }}</text>
            </view>
          </view>
          <view class="row-actions two-actions">
            <button class="soft-btn" @tap="editSouvenir(souvenir)">编辑</button>
            <button class="danger-btn" @tap="removeSouvenir(souvenir)">删除</button>
          </view>
        </view>
      </view>
    </block>

    <block v-else-if="adminTab === 'rules' && canManageSystem">
      <view class="panel">
        <view class="panel-head">
          <text>规则管理</text>
          <button class="plain-btn" @tap="addRule()">添加规则</button>
        </view>
        <view v-for="(rule, index) in ruleForms" :key="index" class="rule-editor">
          <view class="panel-head rule-head">
            <text>规则 {{ index + 1 }}</text>
            <button v-if="ruleForms.length > 1" class="plain-btn" @tap="removeRule(index)">删除</button>
          </view>
          <view class="field">
            <text>标题</text>
            <input v-model="rule.title" placeholder="例如：真实反馈才计入贡献" />
          </view>
          <view class="field">
            <text>说明</text>
            <textarea v-model="rule.summary" maxlength="500" placeholder="请输入规则说明" />
          </view>
        </view>
        <button class="primary-btn submit" :disabled="savingRules" @tap="saveRules()">{{ savingRules ? '保存中' : '保存规则' }}</button>
      </view>
    </block>

    <block v-else-if="adminTab === 'invites' && canManageSystem">
      <view class="panel">
        <view class="panel-head">
          <text>创建邀请码</text>
          <button class="plain-btn" @tap="loadInvites()">刷新</button>
        </view>
        <view class="form-grid">
          <view class="field">
            <text>邀请码</text>
            <input v-model="inviteForm.code" placeholder="留空自动生成" />
          </view>
          <view class="field">
            <text>可用次数</text>
            <input v-model="inviteForm.maxUses" type="number" placeholder="1" />
          </view>
        </view>
        <view class="field">
          <text>角色</text>
          <view class="segmented">
            <button v-for="role in roleOptions" :key="role.value" :class="{ active: inviteForm.role === role.value }" @tap="inviteForm.role = role.value">{{ role.label }}</button>
          </view>
        </view>
        <view class="form-grid">
          <view class="field">
            <text>会员等级</text>
            <input v-model="inviteForm.levelCode" placeholder="bronze / captain / admin" />
            <text class="field-hint">可用：{{ memberLevels.map(item => item.code).join(' / ') || 'bronze / captain / admin' }}</text>
          </view>
          <view class="field">
            <text>绑定小队 ID</text>
            <input v-model="inviteForm.teamId" type="number" placeholder="可不填" />
          </view>
        </view>
        <view class="field">
          <text>备注</text>
          <input v-model="inviteForm.note" placeholder="例如：小凤小队队长邀请" />
        </view>
        <button class="primary-btn submit" :disabled="savingInvite" @tap="saveInvite()">{{ savingInvite ? '创建中' : '创建邀请码' }}</button>
      </view>

      <view class="list-head">
        <text>邀请码列表</text>
        <text>{{ inviteCodes.length }} 个</text>
      </view>
      <view class="team-list">
        <view v-for="invite in inviteCodes" :key="invite.id" class="team-row">
          <view class="team-copy">
            <view class="team-title-line">
              <text class="team-title">{{ invite.code }}</text>
              <text class="pin">{{ roleLabel(invite.role) }}</text>
            </view>
            <text class="team-slogan">{{ invite.note || invite.teamName || '未绑定小队' }}</text>
            <view class="team-meta">
              <text>{{ invite.levelName || invite.memberLevelId || '默认等级' }}</text>
              <text>使用 {{ invite.usedCount }}/{{ invite.maxUses }}</text>
              <text>{{ invite.status }}</text>
            </view>
          </view>
          <view class="row-actions invite-actions">
            <button class="soft-btn" @tap="copyInvite(invite)">复制</button>
            <button v-if="invite.status === 'active'" class="danger-btn" @tap="setInviteStatus(invite, 'disabled')">停用</button>
            <button v-else class="soft-btn" @tap="setInviteStatus(invite, 'active')">启用</button>
          </view>
        </view>
      </view>
    </block>

    <block v-else-if="adminTab === 'users' && canManageSystem">
      <view class="search-card">
        <input v-model="userKeyword" class="search-input" placeholder="搜索昵称或用户名" confirm-type="search" @confirm="loadUsers()" />
        <button class="search-btn" @tap="loadUsers()">搜索</button>
      </view>
      <view class="team-list">
        <view v-for="user in users" :key="user.id" class="team-row">
          <view class="team-copy">
            <view class="team-title-line">
              <text class="team-title">{{ user.nickname || `用户${user.id}` }}</text>
              <text class="pin">{{ roleLabel(user.role || 'member') }}</text>
            </view>
            <text class="team-slogan">{{ user.phone || '未设置用户名' }}</text>
            <view class="team-meta">
              <text>{{ user.levelName || user.levelCode || '默认等级' }}</text>
              <text>贡献 {{ Number(user.totalContribution || 0) }}</text>
              <text>{{ user.status || 'active' }}</text>
            </view>
            <view class="mini-controls">
              <button v-for="role in roleOptions" :key="role.value" :class="{ active: user.role === role.value }" @tap="setUserRole(user, role.value)">{{ role.label }}</button>
              <button :class="{ active: user.status !== 'disabled' }" @tap="setUserStatus(user, 'active')">启用</button>
              <button :class="{ danger: user.status === 'disabled' }" @tap="setUserStatus(user, 'disabled')">禁用</button>
            </view>
          </view>
        </view>
      </view>
    </block>

    <AvatarCropper
      :visible="teamCropperVisible"
      :src="pendingTeamAvatarPath"
      @cancel="closeTeamCropper()"
      @cropped="uploadCroppedTeamAvatar($event)"
    />

    <view v-if="certificatePreviewProduct" class="preview-mask" @tap="closeProductCertificatePreview()">
      <view class="preview-dialog" @tap.stop>
        <view class="preview-dialog-head">
          <text>证书预览</text>
          <button class="plain-btn close-preview" @tap="closeProductCertificatePreview()">关闭</button>
        </view>
        <CertificatePreviewCard
          large
          :product-name="certificatePreviewProduct.name"
          :brand-name="certificatePreviewProduct.brandName"
          :team-name="certificatePreviewProduct.teamName"
          :style-value="certificatePreviewProduct.certificateStyle"
          :avatar-enabled="certificatePreviewProduct.certificateAvatarEnabled"
          :photo-url="productCertificatePhoto(certificatePreviewProduct)"
          :logo-url="certificatePreviewProduct.brandLogoUrl"
        />
      </view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { computed, reactive, ref } from 'vue'
import { onLoad, onShow } from '@dcloudio/uni-app'
import AvatarCropper from '../../components/AvatarCropper.vue'
import CertificatePreviewCard from '../../components/CertificatePreviewCard.vue'
import KzHeader from '../../components/KzHeader.vue'
import {
  createAdminSouvenir,
  createAdminTeam,
  createInviteCode,
  deleteAdminProduct,
  deleteAdminSouvenir,
  deleteAdminTeam,
  getAdminProducts,
  getAdminRules,
  getAdminSouvenirs,
  getAdminTeams,
  getAdminUsers,
  getInviteCodes,
  getMemberLevels,
  updateAdminProduct,
  updateAdminSouvenir,
  updateAdminRules,
  uploadImage,
  updateAdminUserClassification,
  updateInviteCodeStatus,
  type AppRule,
  type User,
  type AdminTeam,
  type AdminUser,
  type InviteCode,
  type MemberLevel,
  type Product,
  type SouvenirClaim
} from '../../api/dui'
import { ApiError, getCachedUser } from '../../api/request'
import { normalizeImageUrl, requireLogin, toast } from '../../utils/nativeData'

const teams = ref<AdminTeam[]>([])
const products = ref<Product[]>([])
const souvenirs = ref<SouvenirClaim[]>([])
const users = ref<AdminUser[]>([])
const inviteCodes = ref<InviteCode[]>([])
const memberLevels = ref<MemberLevel[]>([])
const cachedUser = getCachedUser<User>()
const canManageSystem = cachedUser?.role === 'admin'
const canManageTeam = cachedUser?.role === 'captain' || canManageSystem
type AdminTab = 'teams' | 'products' | 'souvenirs' | 'rules' | 'invites' | 'users'
const adminTab = ref<AdminTab>(canManageSystem ? 'teams' : canManageTeam ? 'products' : 'teams')
const keyword = ref('')
const productKeyword = ref('')
const souvenirKeyword = ref('')
const userKeyword = ref('')
const saving = ref(false)
const uploadingTeamAvatar = ref(false)
const savingSouvenir = ref(false)
const savingRules = ref(false)
const savingInvite = ref(false)
const teamCropperVisible = ref(false)
const pendingTeamAvatarPath = ref('')
const forbidden = ref(false)
const certificatePreviewProduct = ref<Product | null>(null)
const showCreateTeamForm = ref(false)
const editingSouvenirId = ref<number | null>(null)
const roleOptions = [
  { label: '会员', value: 'member' },
  { label: '队长', value: 'captain' },
  { label: '管理员', value: 'admin' }
]
const productStatuses = [
  { label: '收集', value: 'collecting' },
  { label: '投价', value: 'price_voting' },
  { label: '预告', value: 'live_preview' },
  { label: '进行中', value: 'active' },
  { label: '结束', value: 'ended' },
  { label: '停用', value: 'disabled' }
]
const form = reactive({
  name: '',
  avatarUrl: '',
  slogan: '',
  bonusPool: '5000',
  monthlyProductLimit: '10',
  leaderUserId: '',
  isPinned: false
})
const MONTHLY_PRODUCT_LIMIT_MIN = 1
const MONTHLY_PRODUCT_LIMIT_MAX = 10
const MONTHLY_PRODUCT_LIMIT_DEFAULT = 10
const teamAvatarPreview = computed(() => normalizeImageUrl(form.avatarUrl, '/static/mine/images/leader-xiaofeng.png'))
const souvenirForm = reactive({
  name: '',
  imageUrl: '',
  teamId: '',
  quotaTotal: '30',
  quotaLeft: '30',
  status: 'active',
  description: ''
})
const ruleForms = ref<AppRule[]>([])
const inviteForm = reactive({
  code: '',
  role: 'member',
  levelCode: 'bronze',
  teamId: '',
  maxUses: '1',
  note: ''
})

onShow(async () => {
  await load()
  await loadProducts()
  await loadSouvenirs()
  if (canManageSystem) {
    await loadRules()
    await loadUsers()
    await loadInvites()
    await loadLevels()
  }
})

onLoad((query) => {
  if (!query?.tab) return
  setAdminTab(query.tab as AdminTab)
})

function setAdminTab(tab: AdminTab) {
  if (!canAccessTab(tab)) {
    if (!canManageSystem && (tab === 'products' || tab === 'souvenirs')) adminTab.value = 'products'
    else if (!canManageSystem) adminTab.value = 'products'
    else adminTab.value = 'teams'
    return
  }
  adminTab.value = tab
}

function canAccessTab(tab: AdminTab) {
  if (tab === 'teams' || tab === 'rules' || tab === 'invites' || tab === 'users') return canManageSystem
  if (tab === 'products' || tab === 'souvenirs') return canManageSystem || canManageTeam
  return false
}

const monthlyFeaturedCountByTeam = computed(() => {
  const map: Record<number, number> = {}
  for (const product of products.value) {
    if (!isFeaturedProduct(product)) continue
    const teamId = Number(product.currentTeamId || 0)
    if (!teamId) continue
    map[teamId] = (map[teamId] || 0) + 1
  }
  return map
})

const captainTeamIds = computed(() => {
  if (canManageSystem) return [] as number[]
  return teams.value.map((item) => Number(item.id)).filter((id) => Number.isFinite(id) && id > 0)
})

function parseTeamId(rawTeamId: string | number | undefined) {
  const teamId = Number(rawTeamId || 0)
  if (!Number.isFinite(teamId)) return 0
  return Math.max(0, Math.trunc(teamId))
}

function canManageCaptainTeam(teamId: number) {
  if (canManageSystem || !teamId) return false
  return captainTeamIds.value.includes(teamId)
}

const captainPrimaryTeamId = computed(() => {
  if (canManageSystem) return 0
  if (canManageTeam && !canManageSystem && teams.value.length === 1) {
    return Number(teams.value[0]?.id || 0)
  }
  const firstManagedProduct = products.value.find((product) => canManageCaptainTeam(parseTeamId(product.currentTeamId)))
  if (firstManagedProduct) return parseTeamId(firstManagedProduct.currentTeamId)
  return 0
})

function getMonthlyProductLimit(teamId: number) {
  if (!teamId || canManageSystem) return MONTHLY_PRODUCT_LIMIT_MAX
  const team = teams.value.find((item) => Number(item.id) === Number(teamId))
  if (!team) return MONTHLY_PRODUCT_LIMIT_DEFAULT
  return clampMonthlyProductLimit(team.monthlyProductLimit || MONTHLY_PRODUCT_LIMIT_DEFAULT)
}

function monthlyFeaturedCount(teamId: number) {
  return monthlyFeaturedCountByTeam.value[Number(teamId)] || 0
}

function captainTeamLimitLabel(teamId: number) {
  const limit = getMonthlyProductLimit(teamId)
  return `${monthlyFeaturedCount(teamId)}/${limit}`
}

function captainTeamLabel(teamId: number) {
  const limit = getMonthlyProductLimit(teamId)
  return `对外展示产品（每队最多${limit}个）`
}

async function load() {
  try {
    forbidden.value = false
    teams.value = await getAdminTeams(keyword.value.trim())
  } catch (error) {
    handleAuthError(error, '小队加载失败')
  }
}

async function loadProducts() {
  try {
    forbidden.value = false
    products.value = await getAdminProducts(productKeyword.value.trim())
  } catch (error) {
    handleAuthError(error, '产品加载失败')
  }
}

async function loadSouvenirs() {
  try {
    forbidden.value = false
    souvenirs.value = await getAdminSouvenirs(souvenirKeyword.value.trim())
  } catch (error) {
    handleAuthError(error, '纪念品加载失败')
  }
}

async function loadRules() {
  try {
    forbidden.value = false
    const data = await getAdminRules()
    ruleForms.value = data.rules.length ? data.rules.map(rule => ({ ...rule })) : [{ title: '', summary: '' }]
  } catch (error) {
    handleAuthError(error, '规则加载失败')
  }
}

async function loadUsers() {
  try {
    users.value = await getAdminUsers(userKeyword.value.trim())
  } catch (error) {
    handleAuthError(error, '用户加载失败')
  }
}

async function loadInvites() {
  try {
    inviteCodes.value = await getInviteCodes()
  } catch (error) {
    handleAuthError(error, '邀请码加载失败')
  }
}

async function loadLevels() {
  try {
    memberLevels.value = await getMemberLevels()
  } catch {
    memberLevels.value = []
  }
}

function pickLeader(user: AdminUser) {
  form.leaderUserId = String(user.id)
  toast(`已选择 ${user.nickname || `用户${user.id}`}`)
}

function userInitial(user: AdminUser) {
  const name = String(user.nickname || user.phone || user.id || '队').trim()
  return name.slice(0, 1).toUpperCase()
}

function defaultLevelCode(role = 'member') {
  if (role === 'admin') return 'admin'
  if (role === 'captain') return 'captain'
  return 'bronze'
}

function roleLabel(role: string) {
  if (role === 'admin') return '管理员'
  if (role === 'captain') return '队长'
  return '会员'
}

function productStatusLabel(status: string) {
  return productStatuses.find(item => item.value === status)?.label || status
}

function souvenirStatusLabel(status: string) {
  return status === 'disabled' ? '停用' : '启用'
}

function createProduct() {
  const query = captainPrimaryTeamId.value ? `?teamId=${captainPrimaryTeamId.value}` : ''
  openProductEdit(`/pages/admin-product-edit/index${query}`)
}

function editProduct(product: Product) {
  openProductEdit(`/pages/admin-product-edit/index?id=${product.id}`)
}

function previewProductCertificate(product: Product) {
  certificatePreviewProduct.value = product
}

function closeProductCertificatePreview() {
  certificatePreviewProduct.value = null
}

function productCertificatePhoto(product: Product) {
  if (!(Number(product.certificateAvatarEnabled || 0) === 1 || product.certificateAvatarEnabled === true)) return ''
  return product.certificateCaptainPhotoUrl || ''
}

function openProductEdit(url: string) {
  uni.showLoading({ title: '打开中' })
  uni.navigateTo({
    url,
    complete: () => uni.hideLoading(),
    fail: (error) => {
      uni.redirectTo({
        url,
        fail: () => toast(error?.errMsg || '产品编辑页打开失败')
      })
    }
  })
}

function isProductFeatured(product: Product) {
  const value = product.isFeatured
  if (value === undefined) return true
  return Number(value) === 1 || value === true
}

function isFeaturedProduct(product: Product) {
  if (product.status !== 'active') return false
  return isProductFeatured(product)
}

async function toggleProductFeatured(product: Product) {
  const currentlyShown = isFeaturedProduct(product)
  const nextIsFeatured = !currentlyShown
  const teamId = parseTeamId(product.currentTeamId)
  if (nextIsFeatured && canManageTeam && !canManageSystem) {
    if (!teamId) {
      toast('请先绑定小队，再设为对外展示')
      return
    }
    if (!canManageCaptainTeam(teamId)) {
      toast('队长只能操作自己管理的队伍产品')
      return
    }
    const limit = getMonthlyProductLimit(teamId)
    const count = monthlyFeaturedCount(teamId)
    if (count >= limit) {
      toast(`该小队对外展示已达上限（${limit}个）`)
      return
    }
  }
  try {
    await updateAdminProduct(product.id, {
      name: product.name || '',
      subtitle: product.subtitle || '',
      imageUrl: product.imageUrl || '',
      status: nextIsFeatured ? 'active' : product.status || 'collecting',
      bonusPool: Number(product.bonusPool || 0),
      isFeatured: nextIsFeatured,
      currentTeamId: teamId || undefined
    })
    toast(nextIsFeatured ? '已设为对外展示' : '已取消对外展示')
    await loadProducts()
  } catch (error) {
    handleAuthError(error, '切换活动状态失败')
  }
}

function resetSouvenirForm() {
  editingSouvenirId.value = null
  souvenirForm.name = ''
  souvenirForm.imageUrl = ''
  souvenirForm.teamId = ''
  souvenirForm.quotaTotal = '30'
  souvenirForm.quotaLeft = '30'
  souvenirForm.status = 'active'
  souvenirForm.description = ''
}

function editSouvenir(souvenir: SouvenirClaim) {
  editingSouvenirId.value = souvenir.id
  souvenirForm.name = souvenir.name || ''
  souvenirForm.imageUrl = souvenir.imageUrl || ''
  souvenirForm.teamId = souvenir.teamId ? String(souvenir.teamId) : ''
  souvenirForm.quotaTotal = String(souvenir.quotaTotal || 0)
  souvenirForm.quotaLeft = String(souvenir.quotaLeft ?? souvenir.quotaTotal ?? 0)
  souvenirForm.status = souvenir.status === 'disabled' ? 'disabled' : 'active'
  souvenirForm.description = souvenir.description || ''
}

async function saveSouvenir() {
  if (!souvenirForm.name.trim()) {
    toast('请输入纪念品名称')
    return
  }
  if (!souvenirForm.teamId) {
    toast('请输入绑定小队 ID')
    return
  }
  savingSouvenir.value = true
  try {
    const payload = {
      name: souvenirForm.name.trim(),
      imageUrl: souvenirForm.imageUrl.trim(),
      teamId: Number(souvenirForm.teamId),
      quotaTotal: Number(souvenirForm.quotaTotal || 0),
      quotaLeft: souvenirForm.quotaLeft === '' ? undefined : Number(souvenirForm.quotaLeft || 0),
      status: souvenirForm.status,
      description: souvenirForm.description.trim()
    }
    if (editingSouvenirId.value) await updateAdminSouvenir(editingSouvenirId.value, payload)
    else await createAdminSouvenir(payload)
    toast(editingSouvenirId.value ? '纪念品已更新' : '纪念品已添加')
    resetSouvenirForm()
    await loadSouvenirs()
  } catch (error) {
    handleAuthError(error, '保存失败')
  } finally {
    savingSouvenir.value = false
  }
}

function removeProduct(product: Product) {
  uni.showModal({
    title: '删除产品',
    content: `只有没有参与、反馈和上传记录的产品才能删除。确定删除「${product.name}」吗？`,
    confirmText: '删除',
    confirmColor: '#ef4f52',
    success: async (res) => {
      if (!res.confirm) return
      try {
        await deleteAdminProduct(product.id)
        toast('产品已删除')
        await loadProducts()
      } catch (error) {
        handleAuthError(error, '删除失败')
      }
    }
  })
}

function removeSouvenir(souvenir: SouvenirClaim) {
  uni.showModal({
    title: '删除纪念品',
    content: `只有没有领取记录的纪念品才能删除。确定删除「${souvenir.name}」吗？`,
    confirmText: '删除',
    confirmColor: '#ef4f52',
    success: async (res) => {
      if (!res.confirm) return
      try {
        await deleteAdminSouvenir(souvenir.id)
        toast('纪念品已删除')
        if (editingSouvenirId.value === souvenir.id) resetSouvenirForm()
        await loadSouvenirs()
      } catch (error) {
        handleAuthError(error, '删除失败')
      }
    }
  })
}

function addRule() {
  if (ruleForms.value.length >= 12) {
    toast('最多添加12条规则')
    return
  }
  ruleForms.value.push({ title: '', summary: '' })
}

function removeRule(index: number) {
  ruleForms.value.splice(index, 1)
}

async function saveRules() {
  const rules = ruleForms.value
    .map(rule => ({ title: rule.title.trim(), summary: rule.summary.trim() }))
    .filter(rule => rule.title && rule.summary)
  if (!rules.length) {
    toast('至少保留一条完整规则')
    return
  }
  savingRules.value = true
  try {
    const data = await updateAdminRules(rules)
    ruleForms.value = data.rules.map(rule => ({ ...rule }))
    toast('规则已保存')
  } catch (error) {
    handleAuthError(error, '保存失败')
  } finally {
    savingRules.value = false
  }
}

function resetInviteForm() {
  inviteForm.code = ''
  inviteForm.role = 'member'
  inviteForm.levelCode = 'bronze'
  inviteForm.teamId = ''
  inviteForm.maxUses = '1'
  inviteForm.note = ''
}

async function saveInvite() {
  savingInvite.value = true
  try {
    await createInviteCode({
      code: inviteForm.code.trim() || undefined,
      role: inviteForm.role,
      levelCode: inviteForm.levelCode.trim() || defaultLevelCode(inviteForm.role),
      teamId: inviteForm.teamId ? Number(inviteForm.teamId) : null,
      maxUses: Math.max(1, Number(inviteForm.maxUses || 1)),
      note: inviteForm.note.trim()
    })
    toast('邀请码已创建')
    resetInviteForm()
    await loadInvites()
  } catch (error) {
    handleAuthError(error, '创建失败')
  } finally {
    savingInvite.value = false
  }
}

function setInviteStatus(invite: InviteCode, status: 'active' | 'disabled') {
  const verb = status === 'active' ? '启用' : '停用'
  uni.showModal({
    title: `${verb}邀请码`,
    content: `确定${verb}「${invite.code}」吗？`,
    confirmText: verb,
    confirmColor: '#ef4f52',
    success: async (res) => {
      if (!res.confirm) return
      try {
        await updateInviteCodeStatus(invite.id, status)
        toast(`邀请码已${verb}`)
        await loadInvites()
      } catch (error) {
        handleAuthError(error, `${verb}失败`)
      }
    }
  })
}

function copyInvite(invite: InviteCode) {
  uni.setClipboardData({
    data: invite.code,
    success: () => toast('邀请码已复制')
  })
}

async function updateUser(user: AdminUser, patch: Partial<Pick<AdminUser, 'role' | 'status'>>) {
  const nextRole = patch.role || user.role || 'member'
  const nextStatus = patch.status || user.status || 'active'
  const level = user.levelCode || defaultLevelCode(nextRole)
  try {
    await updateAdminUserClassification(user.id, {
      role: nextRole,
      levelCode: level,
      status: nextStatus
    })
    toast('用户权限已更新')
    await loadUsers()
  } catch (error) {
    handleAuthError(error, '更新失败')
  }
}

function setUserRole(user: AdminUser, role: string) {
  updateUser(user, { role })
}

function setUserStatus(user: AdminUser, status: string) {
  updateUser(user, { status })
}

function editTeam(team: AdminTeam) {
  const url = `/pages/admin-team-edit/index?id=${team.id}`
  uni.showLoading({ title: '打开中' })
  uni.navigateTo({
    url,
    complete: () => uni.hideLoading(),
    fail: (error) => {
      uni.redirectTo({
        url,
        fail: () => toast(error?.errMsg || '编辑页打开失败')
      })
    }
  })
}

function editTeamById(teamId: number) {
  const team = teams.value.find((item) => Number(item.id) === Number(teamId))
  if (!team) {
    toast('小队数据不存在，请刷新后重试')
    return
  }
  editTeam(team)
}

function resetForm() {
  form.name = ''
  form.avatarUrl = ''
  form.slogan = ''
  form.bonusPool = '5000'
  form.monthlyProductLimit = '10'
  form.leaderUserId = ''
  form.isPinned = false
}

function openCreateTeamForm() {
  showCreateTeamForm.value = true
}

function hideCreateTeamForm() {
  resetForm()
  showCreateTeamForm.value = false
}

function teamAvatar(team: AdminTeam) {
  return normalizeImageUrl(team.avatarUrl, '/static/mine/images/leader-xiaofeng.png')
}

function chooseTeamAvatar() {
  uni.chooseImage({
    count: 1,
    sizeType: ['compressed'],
    sourceType: ['album', 'camera'],
    success: (result) => {
      const filePath = result.tempFilePaths?.[0]
      if (!filePath) return
      pendingTeamAvatarPath.value = filePath
      teamCropperVisible.value = true
    }
  })
}

function closeTeamCropper() {
  if (uploadingTeamAvatar.value) return
  teamCropperVisible.value = false
  pendingTeamAvatarPath.value = ''
}

async function uploadCroppedTeamAvatar(filePath: string) {
  teamCropperVisible.value = false
  pendingTeamAvatarPath.value = ''
  uploadingTeamAvatar.value = true
  uni.showLoading({ title: '上传中' })
  try {
    const file = await uploadImage(filePath, { kind: 'team-avatar' })
    form.avatarUrl = file.url
    toast('头像已上传')
  } catch (error) {
    handleAuthError(error, '头像上传失败')
  } finally {
    uni.hideLoading()
    uploadingTeamAvatar.value = false
  }
}

async function saveTeam() {
  if (!form.name.trim()) {
    toast('请输入小队名称')
    return
  }
  saving.value = true
  try {
    const monthlyProductLimit = clampMonthlyProductLimit(form.monthlyProductLimit)
    form.monthlyProductLimit = String(monthlyProductLimit)
    const payload = {
      name: form.name.trim(),
      avatarUrl: form.avatarUrl.trim(),
      slogan: form.slogan.trim(),
      bonusPool: Number(form.bonusPool || 0),
      monthlyProductLimit,
      leaderUserId: form.leaderUserId ? Number(form.leaderUserId) : undefined,
      isPinned: form.isPinned ? 1 : 0
    }
    await createAdminTeam(payload)
    toast('小队已添加')
    resetForm()
    showCreateTeamForm.value = false
    await load()
  } catch (error) {
    handleAuthError(error, '保存失败')
  } finally {
    saving.value = false
  }
}

function clampMonthlyProductLimit(value: string | number) {
  const parsed = Number(value || MONTHLY_PRODUCT_LIMIT_DEFAULT)
  if (!Number.isFinite(parsed)) return MONTHLY_PRODUCT_LIMIT_DEFAULT
  return Math.min(MONTHLY_PRODUCT_LIMIT_MAX, Math.max(MONTHLY_PRODUCT_LIMIT_MIN, Math.trunc(parsed)))
}

function removeTeam(team: AdminTeam) {
  uni.showModal({
    title: '删除小队',
    content: `只有没有成员、产品和业务记录的小队才能删除。确定删除「${team.name}」吗？`,
    confirmText: '删除',
    confirmColor: '#ef4f52',
    success: async (res) => {
      if (!res.confirm) return
      try {
        await deleteAdminTeam(team.id)
        toast('小队已删除')
        await load()
      } catch (error) {
        handleAuthError(error, '删除失败')
      }
    }
  })
}

function handleAuthError(error: unknown, message: string) {
  if (error instanceof ApiError && error.statusCode === 401) requireLogin('/pages/admin-teams/index')
  else if (error instanceof ApiError && error.statusCode === 403 && canManageSystem) {
    forbidden.value = true
    toast('只有管理员可以操作')
  }
  else if (error instanceof ApiError && error.message) toast(error.message)
  else toast(message)
}

function goHome() {
  uni.switchTab({ url: '/pages/mine/index' })
}
</script>

<style scoped>
.admin-page {
  min-height: 100vh;
  padding: 28rpx 24rpx calc(160rpx + env(safe-area-inset-bottom));
  background: linear-gradient(180deg, #fff8f2, #fffdfb 54%, #fff7f1);
  color: #321a12;
}

.search-card,
.panel,
.leader-panel,
.team-row {
  border: 1rpx solid #f0ded6;
  border-radius: 20rpx;
  background: rgba(255, 255, 255, .94);
  box-shadow: 0 12rpx 32rpx rgba(112, 54, 30, .06);
}

.admin-tabs {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 10rpx;
  margin-bottom: 18rpx;
  padding: 8rpx;
  border-radius: 24rpx;
  border: 1rpx solid #f0ded6;
  background: rgba(255,255,255,.86);
}

.admin-tab {
  min-width: 0;
  height: 64rpx;
  border-radius: 999rpx;
  color: #75665f;
  font-size: 25rpx;
  font-weight: 850;
  display: flex;
  align-items: center;
  justify-content: center;
}

.admin-tab.active {
  background: #fff0ef;
  color: #ef4f52;
}

.search-card {
  display: flex;
  gap: 14rpx;
  padding: 14rpx;
  margin-bottom: 18rpx;
}

.search-input {
  min-width: 0;
  flex: 1;
  height: 72rpx;
  padding: 0 22rpx;
  border: 1rpx solid #eadbd2;
  border-radius: 16rpx;
  background: #fff;
  color: #321a12;
  font-size: 26rpx;
  box-sizing: border-box;
}

.search-btn,
.plain-btn,
.soft-btn,
.danger-btn,
.primary-btn {
  margin: 0;
  border: 0;
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
}

.search-btn {
  width: 128rpx;
  height: 72rpx;
  border-radius: 16rpx;
  background: #fff0ef;
  color: #ef4f52;
  font-size: 25rpx;
  font-weight: 900;
}

.panel,
.leader-panel {
  padding: 22rpx;
  margin-bottom: 22rpx;
}

.permission-panel {
  display: flex;
  flex-direction: column;
  gap: 14rpx;
}

.permission-title {
  color: #321a12;
  font-size: 32rpx;
  font-weight: 950;
}

.permission-desc {
  color: #786962;
  font-size: 26rpx;
  line-height: 1.45;
}

.panel-head,
.list-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16rpx;
  margin-bottom: 18rpx;
}

.panel-head text,
.list-head text:first-child {
  font-size: 32rpx;
  font-weight: 950;
}

.team-list-head {
  align-items: center;
}

.list-title-copy {
  min-width: 0;
  display: flex;
  align-items: baseline;
  gap: 12rpx;
}

.add-team-entry {
  flex: 0 0 auto;
  width: 176rpx;
  height: 66rpx;
  padding: 0;
  line-height: 66rpx;
  background: #ef4f52;
  color: #fff;
  box-shadow: 0 10rpx 22rpx rgba(239, 79, 82, .16);
}

.list-head text:last-child {
  color: #8a7770;
  font-size: 24rpx;
}

.plain-btn {
  min-width: 128rpx;
  height: 54rpx;
  padding: 0 18rpx;
  border-radius: 999rpx;
  background: #fff7f3;
  color: #9b6a50;
  font-size: 23rpx;
  font-weight: 800;
}

.field {
  display: flex;
  flex-direction: column;
  gap: 10rpx;
  margin-top: 16rpx;
}

.field text {
  color: #4a332b;
  font-size: 25rpx;
  font-weight: 850;
}

.field input {
  height: 72rpx;
  padding: 0 20rpx;
  border: 1rpx solid #eadbd2;
  border-radius: 16rpx;
  background: #fff;
  font-size: 26rpx;
  box-sizing: border-box;
}

.field textarea {
  width: 100%;
  min-height: 150rpx;
  padding: 18rpx 20rpx;
  border: 1rpx solid #eadbd2;
  border-radius: 16rpx;
  background: #fff;
  color: #321a12;
  font-size: 26rpx;
  line-height: 1.45;
  box-sizing: border-box;
}

.field-hint {
  color: #9a8a83 !important;
  font-size: 21rpx !important;
  font-weight: 500 !important;
  line-height: 1.35;
}

.form-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14rpx;
}

.segmented,
.mini-controls {
  display: flex;
  flex-wrap: wrap;
  gap: 10rpx;
}

.segmented button,
.mini-controls button {
  min-width: 104rpx;
  height: 56rpx;
  padding: 0 16rpx;
  border-radius: 999rpx;
  background: #fff8f5;
  border: 1rpx solid #f0ded6;
  color: #725f57;
  font-size: 23rpx;
  font-weight: 850;
}

.segmented button.active,
.mini-controls button.active {
  border-color: #ffb5af;
  background: #fff0ef;
  color: #ef4f52;
}

.mini-controls button.danger {
  border-color: #ffb5af;
  background: #fff0ef;
  color: #ef4f52;
}

.submit {
  width: 100%;
  height: 82rpx;
  margin-top: 24rpx;
  border-radius: 999rpx;
  background: linear-gradient(135deg, #ff6862, #ef4f52);
  color: #fff;
  font-size: 28rpx;
  font-weight: 950;
  box-shadow: 0 16rpx 28rpx rgba(239, 79, 82, .18);
}

.rule-editor {
  margin-top: 18rpx;
  padding: 18rpx;
  border: 1rpx solid #f0ded6;
  border-radius: 18rpx;
  background: #fffaf6;
}

.rule-head {
  margin-bottom: 8rpx;
}

.user-scroll {
  width: 100%;
  height: 104rpx;
  margin-top: 16rpx;
  white-space: nowrap;
}

.user-track {
  display: flex;
  gap: 14rpx;
  height: 100rpx;
  padding: 2rpx 4rpx 6rpx 0;
}

.user-chip {
  flex: 0 0 auto;
  width: 254rpx;
  height: 86rpx;
  padding: 0 18rpx;
  border: 1rpx solid #f2ddd5;
  border-radius: 18rpx;
  background: linear-gradient(180deg, #fffdfb 0%, #fff7f4 100%);
  color: #3d2118;
  display: flex;
  flex-direction: row;
  justify-content: center;
  align-items: center;
  gap: 14rpx;
  box-shadow: 0 8rpx 20rpx rgba(86, 45, 31, .06);
}

.user-chip::after {
  border: 0;
}

.user-chip-avatar {
  flex: 0 0 46rpx;
  width: 46rpx;
  height: 46rpx;
  border-radius: 50%;
  background: #ffefed;
  color: #ef4f52;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 23rpx;
  font-weight: 950;
}

.user-chip-copy {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  justify-content: center;
  line-height: 1.15;
}

.user-chip-name,
.user-chip-id {
  width: 100%;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.user-chip-name {
  color: #3d2118;
  font-size: 24rpx;
  font-weight: 900;
}

.user-chip-id {
  margin-top: 6rpx;
  color: #ef4f52;
  font-size: 20rpx;
  font-weight: 850;
}

.team-list {
  display: grid;
  gap: 16rpx;
}

.team-row {
  padding: 22rpx;
}

.product-row {
  width: 100%;
  overflow: hidden;
  box-sizing: border-box;
}

.product-copy {
  min-width: 0;
  width: 100%;
  overflow: hidden;
}

.product-copy .team-title-line {
  overflow: hidden;
}

.product-copy .team-title {
  max-width: 100%;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.product-title {
  flex: 1 1 0;
  min-width: 0;
  width: 0;
}

.product-copy .team-slogan {
  max-width: 100%;
}

.product-copy .team-meta {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 8rpx 16rpx;
}

.product-copy .team-meta text {
  min-width: 0;
  max-width: 100%;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.product-actions {
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 10rpx;
}

.product-actions button {
  width: 100%;
  min-width: 0;
  padding: 0 8rpx;
  font-size: 24rpx;
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.admin-team-row {
  display: block;
  overflow: hidden;
}

.team-main {
  display: flex;
  align-items: flex-start;
  gap: 18rpx;
  min-width: 0;
  width: 100%;
}

.admin-team-row .team-copy {
  flex: 1;
  min-width: 0;
  overflow: hidden;
}

.team-row-avatar {
  width: 92rpx;
  height: 92rpx;
  flex: 0 0 92rpx;
  border-radius: 50%;
  background: #fff0ef;
  border: 4rpx solid #fff;
  box-shadow: 0 8rpx 20rpx rgba(239, 79, 82, .12);
}

.team-avatar-editor {
  display: flex;
  align-items: center;
  gap: 18rpx;
  padding: 18rpx;
  border-radius: 18rpx;
  background: #fff8f3;
  border: 1rpx solid #f0ded6;
}

.team-avatar-preview {
  width: 108rpx;
  height: 108rpx;
  flex: 0 0 108rpx;
  border-radius: 50%;
  background: #fff0ef;
  border: 4rpx solid #fff;
}

.team-avatar-actions {
  flex: 1;
  min-width: 0;
  display: flex;
  align-items: center;
  gap: 12rpx;
  flex-wrap: wrap;
}

.team-title-line {
  display: flex;
  align-items: center;
  gap: 12rpx;
  min-width: 0;
  width: 100%;
}

.team-title {
  flex: 1;
  min-width: 0;
  display: block;
  color: #30180f;
  font-size: 32rpx;
  font-weight: 950;
  line-height: 1.25;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.pin {
  flex: 0 0 auto;
  padding: 5rpx 12rpx;
  border-radius: 999rpx;
  background: #fff0d8;
  color: #c87824;
  font-size: 21rpx;
  font-weight: 900;
}

.team-slogan {
  display: block;
  width: 100%;
  margin-top: 8rpx;
  color: #786962;
  font-size: 25rpx;
  line-height: 1.45;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.team-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 10rpx 18rpx;
  margin-top: 14rpx;
  color: #8a7770;
  font-size: 23rpx;
  line-height: 1.35;
}

.team-meta text {
  flex: 0 0 auto;
  max-width: 100%;
  color: #8a7770;
  white-space: nowrap;
}

.row-actions {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12rpx;
  margin-top: 18rpx;
}

.team-manage-actions {
  grid-template-columns: repeat(2, minmax(0, 1fr));
}

.team-manage-actions .edit-btn {
  height: 72rpx;
}

.invite-actions {
  grid-template-columns: minmax(0, 1fr);
}

.two-actions {
  grid-template-columns: repeat(2, minmax(0, 1fr));
}

.soft-btn,
.danger-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  min-width: 0;
  height: 68rpx;
  padding: 0 12rpx;
  border-radius: 999rpx;
  font-size: 25rpx;
  font-weight: 900;
  line-height: 68rpx;
  box-sizing: border-box;
}

.soft-btn::after,
.danger-btn::after {
  border: 0;
}

.soft-btn {
  background: #fff7f3;
  color: #9b6a50;
}

.edit-btn {
  background: linear-gradient(135deg, #fff0ef, #fff8f4);
  color: #ef4f52;
}

.danger-btn {
  background: #fff0ef;
  color: #ef4f52;
}

.preview-mask {
  position: fixed;
  inset: 0;
  z-index: 1000;
  padding: 42rpx 24rpx calc(42rpx + env(safe-area-inset-bottom));
  background: rgba(44, 25, 16, .46);
  display: flex;
  align-items: center;
  justify-content: center;
  box-sizing: border-box;
}

.preview-dialog {
  width: 100%;
  max-height: 88vh;
  padding: 24rpx;
  border-radius: 28rpx;
  background: #fffdfb;
  box-shadow: 0 28rpx 72rpx rgba(38, 19, 10, .24);
  box-sizing: border-box;
}

.preview-dialog-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16rpx;
  margin-bottom: 18rpx;
}

.preview-dialog-head text {
  color: #321a12;
  font-size: 32rpx;
  font-weight: 950;
}

.close-preview {
  width: 112rpx;
  min-width: 112rpx;
}
</style>
