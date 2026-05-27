<script setup lang="ts">
interface Props {
  variant?: 'default' | 'accent' | 'success' | 'warning' | 'danger' | 'info' | 'muted'
  size?: 'sm' | 'md'
  dot?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  variant: 'default',
  size: 'md',
  dot: false,
})
</script>

<template>
  <span class="z-badge" :class="[`z-badge--${variant}`, `z-badge--${size}`]">
    <span v-if="dot" class="z-badge__dot" />
    <slot />
  </span>
</template>

<style scoped>
.z-badge {
  display: inline-flex;
  align-items: center;
  gap: var(--z-space-1);
  border-radius: var(--z-radius-full);
  font-weight: var(--z-font-medium);
  white-space: nowrap;
  letter-spacing: 0.02em;
}

.z-badge--sm { font-size: var(--z-text-2xs); padding: 2px var(--z-space-2); }
.z-badge--md { font-size: var(--z-text-xs);  padding: var(--z-space-1) var(--z-space-2); }

.z-badge__dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: currentColor;
  flex-shrink: 0;
}

.z-badge--default { background: var(--z-bg-elevated);    color: var(--z-text-secondary); border: 1px solid var(--z-border); }
.z-badge--accent  { background: var(--z-accent-muted);   color: var(--z-accent-light);   border: 1px solid var(--z-accent-border); }
.z-badge--success { background: var(--z-success-muted);  color: var(--z-success);        border: 1px solid rgba(16, 185, 129, 0.3); }
.z-badge--warning { background: var(--z-warning-muted);  color: var(--z-warning);        border: 1px solid rgba(245, 158, 11, 0.3); }
.z-badge--danger  { background: var(--z-danger-muted);   color: var(--z-danger);         border: 1px solid rgba(239, 68, 68, 0.3); }
.z-badge--info    { background: var(--z-info-muted);     color: var(--z-info);           border: 1px solid rgba(59, 130, 246, 0.3); }
.z-badge--muted   { background: transparent;             color: var(--z-text-muted);     border: 1px solid var(--z-border); }
</style>
