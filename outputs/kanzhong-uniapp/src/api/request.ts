export const API_BASE = import.meta.env.VITE_DUI_API_BASE || '/dui/api'
const TOKEN_KEY = 'kanzhongAuthToken'
const USER_KEY = 'kanzhongUser'

export interface ApiEnvelope<T> {
  ok: boolean
  data: T
  error?: string
  message?: string
}

export class ApiError extends Error {
  statusCode: number
  code: string
  data?: unknown

  constructor(message: string, statusCode: number, code = message, data?: unknown) {
    super(message)
    this.name = 'ApiError'
    this.statusCode = statusCode
    this.code = code
    this.data = data
  }
}

export function getToken() {
  return uni.getStorageSync(TOKEN_KEY) || ''
}

export function setSession(token: string, user: unknown) {
  uni.setStorageSync(TOKEN_KEY, token)
  uni.setStorageSync(USER_KEY, user)
}

export function clearSession() {
  uni.removeStorageSync(TOKEN_KEY)
  uni.removeStorageSync(USER_KEY)
}

export function getCachedUser<T>() {
  return (uni.getStorageSync(USER_KEY) || null) as T | null
}

function friendlyError(code?: string) {
  const map: Record<string, string> = {
    USERNAME_INVALID: '请输入 2-32 位用户名',
    PASSWORD_TOO_SHORT: '密码至少 6 位',
    INVITE_CODE_REQUIRED: '请输入邀请码',
    INVITE_CODE_INVALID: '邀请码不存在或已失效',
    INVITE_CODE_EXISTS: '邀请码已存在，请换一个',
    USERNAME_EXISTS: '该用户名已存在',
    LOGIN_FIELDS_REQUIRED: '请输入用户名和密码',
    PHONE_OR_PASSWORD_WRONG: '用户名或密码错误',
    IMAGE_ONLY: '只能上传图片文件',
    FILE_REQUIRED: '请先选择要上传的图片',
    FILE_TOO_LARGE: '图片过大，请压缩到 10MB 以内后再上传',
    MULTIPART_BOUNDARY_REQUIRED: '上传格式不正确，请重新选择图片',
    UPLOAD_FAILED: '图片上传失败，请稍后重试',
    PRODUCT_NOT_FOUND: '产品不存在',
    PRODUCT_REQUIRED: '请选择对应产品',
    TEAM_NOT_FOUND: '小队不存在',
    TEAM_HAS_RELATED_DATA: '该小队已有成员、产品或业务记录，不能直接删除',
    TEAM_NOT_JOINED: '请先加入该小队',
    TEAM_LEADER_CANNOT_LEAVE: '队长不能直接退出自己管理的小队',
    TEAM_LEADER_ROLE_REQUIRED: '该用户仍在管理小队，不能改成普通成员或禁用',
    ADDRESS_REQUIRED: '请先填写收货地址',
    REQUEST_FAILED: '请求失败'
  }
  return code ? map[code] : ''
}

export function request<T>(path: string, options: UniApp.RequestOptions = {}) {
  const token = getToken()

  return new Promise<T>((resolve, reject) => {
    uni.request({
      url: `${API_BASE}${path}`,
      method: options.method || 'GET',
      data: options.data,
      header: {
        'Content-Type': 'application/json',
        ...(token ? { Authorization: `Bearer ${token}` } : {}),
        ...(options.header || {})
      },
      success(response) {
        const body = response.data as ApiEnvelope<T>
        if (response.statusCode < 200 || response.statusCode >= 300 || body?.ok === false) {
          const code = body?.error || 'REQUEST_FAILED'
          reject(new ApiError(body?.message || friendlyError(code) || code, response.statusCode, code, body?.data))
          return
        }
        resolve(body.data)
      },
      fail(error) {
        reject(new ApiError(error.errMsg || 'NETWORK_ERROR', 0))
      }
    })
  })
}

export function uploadFile<T>(path: string, filePath: string, formData: Record<string, unknown> = {}) {
  const token = getToken()
  const canUseFetchUpload = typeof fetch === 'function'
    && typeof FormData === 'function'
    && /^(blob:|data:|https?:)/.test(filePath)

  if (canUseFetchUpload) {
    return uploadFileWithFetch<T>(path, filePath, formData, token)
  }

  return new Promise<T>((resolve, reject) => {
    uni.uploadFile({
      url: `${API_BASE}${path}`,
      filePath,
      name: 'file',
      formData,
      header: {
        ...(token ? { Authorization: `Bearer ${token}` } : {})
      },
      success(response) {
        let body: ApiEnvelope<T> | null = null
        try {
          body = JSON.parse(String(response.data || '{}')) as ApiEnvelope<T>
        } catch {
          body = null
        }
        if (response.statusCode < 200 || response.statusCode >= 300 || body?.ok === false || !body) {
          const code = body?.error || 'UPLOAD_FAILED'
          reject(new ApiError(body?.message || friendlyError(code) || code, response.statusCode, code, body?.data))
          return
        }
        resolve(body.data)
      },
      fail(error) {
        reject(new ApiError(error.errMsg || 'UPLOAD_FAILED', 0))
      }
    })
  })
}

async function uploadFileWithFetch<T>(path: string, filePath: string, formData: Record<string, unknown>, token: string) {
  try {
    const fileResponse = await fetch(filePath)
    if (!fileResponse.ok) throw new ApiError('FILE_READ_FAILED', fileResponse.status)

    const blob = await fileResponse.blob()
    const payload = new FormData()
    const ext = blob.type?.split('/')[1] || 'jpg'
    payload.append('file', blob, `upload.${ext}`)
    Object.entries(formData).forEach(([key, value]) => {
      if (value !== undefined && value !== null) payload.append(key, String(value))
    })

    const response = await fetch(`${API_BASE}${path}`, {
      method: 'POST',
      headers: {
        ...(token ? { Authorization: `Bearer ${token}` } : {})
      },
      body: payload
    })
    const body = await response.json().catch(() => null) as ApiEnvelope<T> | null
    if (!response.ok || body?.ok === false || !body) {
      const code = body?.error || 'UPLOAD_FAILED'
      throw new ApiError(body?.message || friendlyError(code) || code, response.status, code, body?.data)
    }
    return body.data
  } catch (error) {
    if (error instanceof ApiError) throw error
    throw new ApiError('UPLOAD_FAILED', 0)
  }
}
