<script setup lang="ts">
interface Props {
  variant?: 'default' | 'elevated' | 'glass' | 'bordered'
  padding?: 'none' | 'sm' | 'md' | 'lg'
  hoverable?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  variant: 'default',
  padding: 'md',
  hoverable: false,
})
</script>

<template>
  <div
    class="z-card"
    :class="[
      `z-card--${variant}`,
      `z-card--pad-${padding}`,
      { 'z-card--hoverable': hoverable }
    ]"
  >
    <slot />
  </div>
</template>

<style scoped>
.z-card {
  border-radius: var(--z-radius-lg);
  border: 1px solid var(--z-border);
  transition: var(--z-transition-base);
}

.z-card--pad-none { padding: 0; }
.z-card--pad-sm   { padding: var(--z-space-3); }
.z-card--pad-md   { padding: var(--z-space-6); }
.z-card--pad-lg   { padding: var(--z-space-8); }

.z-card--default  { background: var(--z-bg-surface); }
.z-card--elevated { background: var(--z-bg-elevated); box-shadow: var(--z-shadow-md); }
.z-card--glass {
  background: rgba(24, 24, 31, 0.6);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border-color: rgba(255, 255, 255, 0.06);
}
.z-card--bordered {
  background: transparent;
  border: 1px solid var(--z-border);
}

.z-card--hoverable:hover {
  border-color: var(--z-border-hover);
  transform: translateY(-2px);
  box-shadow: var(--z-shadow-lg);
}
</style>
