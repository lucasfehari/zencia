import type { AuthResponse, LoginRequest, TokenResponse } from '@zencia/shared-types'

const API_BASE = typeof window !== 'undefined'
  ? (window as any).__NUXT_CONFIG__?.apiBase ?? 'http://localhost:8000/api/v1'
  : process.env.NUXT_PUBLIC_API_BASE ?? 'http://localhost:8000/api/v1'

let accessToken: string | null = null

export function setAccessToken(token: string | null) {
  accessToken = token
}

async function request<T>(path: string, init: RequestInit = {}): Promise<T> {
  const headers: Record<string, string> = {
    'Content-Type': 'application/json',
    ...(init.headers as Record<string, string> ?? {}),
  }

  if (accessToken) {
    headers['Authorization'] = `Bearer ${accessToken}`
  }

  const res = await fetch(`${API_BASE}${path}`, { ...init, headers })

  if (!res.ok) {
    const error = await res.json().catch(() => ({ detail: res.statusText }))
    throw Object.assign(
      new Error(error.detail ?? 'Request failed'),
      { status: res.status, data: error },
    )
  }

  if (res.status === 204) return null as T
  return res.json() as Promise<T>
}

export const authApi = {
  login: (data: LoginRequest) =>
    request<AuthResponse>('/auth/login', { method: 'POST', body: JSON.stringify(data) }),

  refresh: (refresh_token: string) =>
    request<TokenResponse>('/auth/refresh', { method: 'POST', body: JSON.stringify({ refresh_token }) }),

  logout: () =>
    request<void>('/auth/logout', { method: 'POST' }),
}

export const agenciesApi = {
  getMe: () => request<any>('/agencies/me'),

  getUsers: () => request<any[]>('/agencies/me/users'),

  invite: (data: { email: string; role: string }) =>
    request('/agencies/me/invite', { method: 'POST', body: JSON.stringify(data) }),
}

export const clientsApi = {
  list: () => request<any[]>('/clients'),

  get: (id: string) => request<any>(`/clients/${id}`),

  create: (data: any) =>
    request('/clients', { method: 'POST', body: JSON.stringify(data) }),

  update: (id: string, data: any) =>
    request(`/clients/${id}`, { method: 'PUT', body: JSON.stringify(data) }),

  remove: (id: string) =>
    request(`/clients/${id}`, { method: 'DELETE' }),
}

export const projectsApi = {
  list: (params?: { client_id?: string; status?: string }) => {
    const qs = params ? '?' + new URLSearchParams(params as any).toString() : ''
    return request<any[]>(`/projects${qs}`)
  },

  get: (id: string) => request<any>(`/projects/${id}`),

  create: (data: any) =>
    request('/projects', { method: 'POST', body: JSON.stringify(data) }),

  update: (id: string, data: any) =>
    request(`/projects/${id}`, { method: 'PUT', body: JSON.stringify(data) }),

  remove: (id: string) =>
    request(`/projects/${id}`, { method: 'DELETE' }),
}

export const tasksApi = {
  list: (projectId: string) => request<any[]>(`/projects/${projectId}/tasks`),

  get: (id: string) => request<any>(`/tasks/${id}`),

  create: (data: any) =>
    request('/tasks', { method: 'POST', body: JSON.stringify(data) }),

  update: (id: string, data: any) =>
    request(`/tasks/${id}`, { method: 'PATCH', body: JSON.stringify(data) }),

  remove: (id: string) =>
    request(`/tasks/${id}`, { method: 'DELETE' }),

  startTimer: (id: string) =>
    request(`/tasks/${id}/timer/start`, { method: 'POST' }),

  stopTimer: (id: string) =>
    request(`/tasks/${id}/timer/stop`, { method: 'POST' }),
}

export const workflowsApi = {
  list: () => request<any[]>('/workflows'),

  get: (id: string) => request<any>(`/workflows/${id}`),

  create: (data: any) =>
    request('/workflows', { method: 'POST', body: JSON.stringify(data) }),

  update: (id: string, data: any) =>
    request(`/workflows/${id}`, { method: 'PUT', body: JSON.stringify(data) }),
}

export const approvalsApi = {
  list: (taskId: string) => request<any[]>(`/tasks/${taskId}/approvals`),

  create: (taskId: string, data: any) =>
    request(`/tasks/${taskId}/approvals`, { method: 'POST', body: JSON.stringify(data) }),

  getByToken: (token: string) => request<any>(`/approvals/token/${token}`),

  respond: (token: string, data: { status: 'approved' | 'rejected'; comments?: string }) =>
    request(`/approvals/token/${token}/respond`, { method: 'POST', body: JSON.stringify(data) }),
}

export const financialApi = {
  createContract: (data: any) =>
    request('/financial/contracts', { method: 'POST', body: JSON.stringify(data) }),

  listContracts: () => request<any[]>('/financial/contracts'),

  createInvoice: (data: any) =>
    request('/financial/invoices', { method: 'POST', body: JSON.stringify(data) }),

  listInvoices: (params?: { status?: string }) => {
    const qs = params ? '?' + new URLSearchParams(params as any).toString() : ''
    return request<any[]>(`/financial/invoices${qs}`)
  },

  markPaid: (invoiceId: string, data: any) =>
    request(`/financial/invoices/${invoiceId}/mark-paid`, { method: 'PATCH', body: JSON.stringify(data) }),

  getProfitability: (clientId: string, params?: { period_start?: string; period_end?: string }) => {
    const qs = params ? '?' + new URLSearchParams(params as any).toString() : ''
    return request<any>(`/financial/profitability/${clientId}${qs}`)
  },
}

export { request }
