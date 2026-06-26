export const API_BASE = 'https://www.kanzhong.com/dui/api'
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

  constructor(message: string, statusCode: number) {
    super(message)
    this.name = 'ApiError'
    this.statusCode = statusCode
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
          reject(new ApiError(body?.error || body?.message || 'REQUEST_FAILED', response.statusCode))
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
          reject(new ApiError(body?.error || body?.message || 'UPLOAD_FAILED', response.statusCode))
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
      throw new ApiError(body?.error || body?.message || 'UPLOAD_FAILED', response.status)
    }
    return body.data
  } catch (error) {
    if (error instanceof ApiError) throw error
    throw new ApiError('UPLOAD_FAILED', 0)
  }
}
