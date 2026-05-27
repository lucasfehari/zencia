import { ref } from 'vue'

export interface ToastItem {
  id: string
  type: 'success' | 'error' | 'warning' | 'info'
  message: string
  duration?: number
}

const toasts = ref<ToastItem[]>([])

export function useToast() {
  function add(item: Omit<ToastItem, 'id'>) {
    const id = crypto.randomUUID()
    toasts.value.push({ id, duration: 4000, ...item })
    setTimeout(() => remove(id), item.duration ?? 4000)
  }

  function remove(id: string) {
    toasts.value = toasts.value.filter(t => t.id !== id)
  }

  const success = (message: string) => add({ type: 'success', message })
  const error   = (message: string) => add({ type: 'error',   message })
  const warning = (message: string) => add({ type: 'warning', message })
  const info    = (message: string) => add({ type: 'info',    message })

  return { toasts, add, remove, success, error, warning, info }
}
