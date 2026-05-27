import { ref, computed } from 'vue'
import { setAccessToken, authApi } from '@zencia/api-client'
import type { LoginRequest } from '@zencia/shared-types'

interface AuthUser {
  id: string
  name: string
  email: string
  role: string
  agency_id: string
  avatar_url?: string
  status: string
}

const user = ref<AuthUser | null>(null)
const refreshToken = ref<string | null>(null)
const isLoading = ref(false)
const error = ref<string | null>(null)

export function useAuth() {
  const isAuthenticated = computed(() => !!user.value)
  const isAdmin = computed(() => user.value?.role === 'agency_admin')

  async function login(credentials: LoginRequest) {
    isLoading.value = true
    error.value = null
    try {
      const res = await authApi.login(credentials)
      user.value = res.user
      refreshToken.value = res.tokens.refresh_token
      setAccessToken(res.tokens.access_token)

      if (process.client) {
        localStorage.setItem('z_refresh_token', res.tokens.refresh_token)
      }

      return res
    }
    catch (e: any) {
      error.value = e.message ?? 'Erro ao fazer login.'
      throw e
    }
    finally {
      isLoading.value = false
    }
  }

  async function logout() {
    try {
      await authApi.logout()
    }
    catch {}
    user.value = null
    refreshToken.value = null
    setAccessToken(null)
    if (process.client) {
      localStorage.removeItem('z_refresh_token')
    }
  }

  function initFromStorage() {
    if (!process.client) return
    const stored = localStorage.getItem('z_refresh_token')
    if (stored) refreshToken.value = stored
  }

  return {
    user,
    isAuthenticated,
    isAdmin,
    isLoading,
    error,
    login,
    logout,
    initFromStorage,
  }
}
