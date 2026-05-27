import { ref } from 'vue'

export function useTimer() {
  const running = ref(false)
  const elapsed = ref(0) // seconds
  let interval: ReturnType<typeof setInterval> | null = null
  let startedAt: number | null = null

  const formatted = computed(() => {
    const h = Math.floor(elapsed.value / 3600).toString().padStart(2, '0')
    const m = Math.floor((elapsed.value % 3600) / 60).toString().padStart(2, '0')
    const s = (elapsed.value % 60).toString().padStart(2, '0')
    return `${h}:${m}:${s}`
  })

  function start() {
    if (running.value) return
    running.value = true
    startedAt = Date.now() - elapsed.value * 1000
    interval = setInterval(() => {
      elapsed.value = Math.floor((Date.now() - startedAt!) / 1000)
    }, 1000)
  }

  function stop() {
    if (!running.value) return
    running.value = false
    if (interval) clearInterval(interval)
    interval = null
  }

  function reset() {
    stop()
    elapsed.value = 0
    startedAt = null
  }

  function toggle() {
    running.value ? stop() : start()
  }

  return { running, elapsed, formatted, start, stop, reset, toggle }
}
