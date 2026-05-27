<script setup lang="ts">
interface Props {
  modelValue?: string | number
  label?: string
  placeholder?: string
  type?: string
  error?: string
  hint?: string
  disabled?: boolean
  required?: boolean
  size?: 'sm' | 'md' | 'lg'
}

const props = withDefaults(defineProps<Props>(), {
  type: 'text',
  size: 'md',
})

const emit = defineEmits<{
  'update:modelValue': [value: string]
}>()
</script>

<template>
  <div class="z-field" :class="{ 'z-field--error': error, 'z-field--disabled': disabled }">
    <label v-if="label" class="z-field__label">
      {{ label }}
      <span v-if="required" class="z-field__required" aria-hidden="true">*</span>
    </label>
    <div class="z-field__wrapper">
      <span v-if="$slots.prefix" class="z-field__prefix">
        <slot name="prefix" />
      </span>
      <input
        class="z-field__input"
        :class="[
          `z-field__input--${size}`,
          {
            'z-field__input--has-prefix': $slots.prefix,
            'z-field__input--has-suffix': $slots.suffix,
          }
        ]"
        :type="type"
        :value="modelValue"
        :placeholder="placeholder"
        :disabled="disabled"
        :required="required"
        @input="emit('update:modelValue', ($event.target as HTMLInputElement).value)"
        v-bind="$attrs"
      />
      <span v-if="$slots.suffix" class="z-field__suffix">
        <slot name="suffix" />
      </span>
    </div>
    <p v-if="error" class="z-field__error">{{ error }}</p>
    <p v-else-if="hint" class="z-field__hint">{{ hint }}</p>
  </div>
</template>

<style scoped>
.z-field {
  display: flex;
  flex-direction: column;
  gap: var(--z-space-2);
}

.z-field__label {
  font-size: var(--z-text-sm);
  font-weight: var(--z-font-medium);
  color: var(--z-text-secondary);
  display: flex;
  align-items: center;
  gap: var(--z-space-1);
}

.z-field__required { color: var(--z-danger); }

.z-field__wrapper {
  position: relative;
  display: flex;
  align-items: center;
}

.z-field__prefix,
.z-field__suffix {
  position: absolute;
  display: flex;
  align-items: center;
  color: var(--z-text-muted);
  pointer-events: none;
}
.z-field__prefix { left: var(--z-space-3); }
.z-field__suffix { right: var(--z-space-3); }

.z-field__input {
  width: 100%;
  background: var(--z-bg-surface);
  border: 1px solid var(--z-border);
  border-radius: var(--z-radius-md);
  color: var(--z-text-primary);
  transition: var(--z-transition-fast);
  font-family: var(--z-font-sans);
}

.z-field__input::placeholder { color: var(--z-text-muted); }

.z-field__input--sm { height: 32px; padding: 0 var(--z-space-3); font-size: var(--z-text-xs); }
.z-field__input--md { height: 40px; padding: 0 var(--z-space-4); font-size: var(--z-text-sm); }
.z-field__input--lg { height: 48px; padding: 0 var(--z-space-4); font-size: var(--z-text-base); }

.z-field__input--has-prefix { padding-left: calc(var(--z-space-3) + 24px); }
.z-field__input--has-suffix { padding-right: calc(var(--z-space-3) + 24px); }

.z-field__input:focus {
  outline: none;
  border-color: var(--z-accent);
  background: var(--z-bg-elevated);
  box-shadow: 0 0 0 3px var(--z-accent-muted);
}

.z-field__input:hover:not(:focus):not(:disabled) {
  border-color: var(--z-border-hover);
}

.z-field__input:disabled {
  opacity: 0.4;
  cursor: not-allowed;
}

.z-field--error .z-field__input {
  border-color: var(--z-danger);
  background: var(--z-danger-muted);
}
.z-field--error .z-field__input:focus {
  box-shadow: 0 0 0 3px rgba(239, 68, 68, 0.15);
}

.z-field__error {
  font-size: var(--z-text-xs);
  color: var(--z-danger);
  display: flex;
  align-items: center;
  gap: var(--z-space-1);
}

.z-field__hint {
  font-size: var(--z-text-xs);
  color: var(--z-text-muted);
}
</style>
