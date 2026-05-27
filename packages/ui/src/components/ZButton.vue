<script setup lang="ts">
interface Props {
  variant?: 'primary' | 'secondary' | 'ghost' | 'danger' | 'success'
  size?: 'sm' | 'md' | 'lg'
  loading?: boolean
  disabled?: boolean
  full?: boolean
  icon?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  variant: 'primary',
  size: 'md',
  loading: false,
  disabled: false,
  full: false,
  icon: false,
})
</script>

<template>
  <button
    class="z-btn"
    :class="[
      `z-btn--${variant}`,
      `z-btn--${size}`,
      { 'z-btn--loading': loading, 'z-btn--full': full, 'z-btn--icon': icon }
    ]"
    :disabled="disabled || loading"
    v-bind="$attrs"
  >
    <span v-if="loading" class="z-btn__spinner" aria-hidden="true" />
    <slot />
  </button>
</template>

<style scoped>
.z-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--z-space-2);
  font-family: var(--z-font-sans);
  font-weight: var(--z-font-medium);
  border-radius: var(--z-radius-md);
  border: 1px solid transparent;
  cursor: pointer;
  transition: var(--z-transition-fast);
  white-space: nowrap;
  user-select: none;
  letter-spacing: 0.01em;
  position: relative;
  overflow: hidden;
}

/* Sizes */
.z-btn--sm { font-size: var(--z-text-xs);   padding: var(--z-space-2) var(--z-space-3); height: 32px; }
.z-btn--md { font-size: var(--z-text-sm);   padding: var(--z-space-2) var(--z-space-4); height: 40px; }
.z-btn--lg { font-size: var(--z-text-base); padding: var(--z-space-3) var(--z-space-6); height: 48px; }

.z-btn--icon.z-btn--sm { width: 32px; padding: 0; }
.z-btn--icon.z-btn--md { width: 40px; padding: 0; }
.z-btn--icon.z-btn--lg { width: 48px; padding: 0; }

.z-btn--full { width: 100%; }

/* Primary */
.z-btn--primary {
  background: var(--z-accent);
  color: #fff;
  border-color: var(--z-accent);
}
.z-btn--primary:hover:not(:disabled) {
  background: var(--z-accent-hover);
  border-color: var(--z-accent-hover);
  box-shadow: var(--z-shadow-glow);
  transform: translateY(-1px);
}
.z-btn--primary:active:not(:disabled) {
  transform: translateY(0);
  box-shadow: none;
}

/* Secondary */
.z-btn--secondary {
  background: var(--z-bg-elevated);
  color: var(--z-text-primary);
  border-color: var(--z-border);
}
.z-btn--secondary:hover:not(:disabled) {
  background: var(--z-bg-surface);
  border-color: var(--z-border-hover);
  transform: translateY(-1px);
}

/* Ghost */
.z-btn--ghost {
  background: transparent;
  color: var(--z-text-secondary);
  border-color: transparent;
}
.z-btn--ghost:hover:not(:disabled) {
  background: var(--z-bg-elevated);
  color: var(--z-text-primary);
}

/* Danger */
.z-btn--danger {
  background: var(--z-danger-muted);
  color: var(--z-danger);
  border-color: rgba(239, 68, 68, 0.3);
}
.z-btn--danger:hover:not(:disabled) {
  background: var(--z-danger);
  color: #fff;
  transform: translateY(-1px);
}

/* Success */
.z-btn--success {
  background: var(--z-success-muted);
  color: var(--z-success);
  border-color: rgba(16, 185, 129, 0.3);
}
.z-btn--success:hover:not(:disabled) {
  background: var(--z-success);
  color: #fff;
  transform: translateY(-1px);
}

/* Disabled / Loading */
.z-btn:disabled {
  opacity: 0.4;
  cursor: not-allowed;
  transform: none !important;
  box-shadow: none !important;
}
.z-btn--loading { cursor: wait; }

/* Spinner */
.z-btn__spinner {
  width: 14px;
  height: 14px;
  border: 2px solid currentColor;
  border-top-color: transparent;
  border-radius: 50%;
  animation: z-spin 0.7s linear infinite;
  flex-shrink: 0;
}

@keyframes z-spin {
  to { transform: rotate(360deg); }
}
</style>
