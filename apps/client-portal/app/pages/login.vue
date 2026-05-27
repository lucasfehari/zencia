<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'

definePageMeta({ layout: false })

const router  = useRouter()
const email   = ref('')
const loading = ref(false)
const error   = ref('')

async function handleLogin() {
  if (!email.value.trim()) {
    error.value = 'Informe seu email.'
    return
  }
  loading.value = true
  error.value   = ''

  try {
    // TODO: POST /api/v1/portal/send-magic-link
    await new Promise(r => setTimeout(r, 1200))
    // Simular envio
    router.push('/check-email')
  } catch (e) {
    error.value = 'Erro ao enviar link. Tente novamente.'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="portal-auth">
    <div class="portal-auth-card">
      <div class="portal-auth-logo">
        <span class="portal-logo-dot" />
        Zencia
      </div>
      <p class="portal-auth-subtitle">
        Portal do Cliente. Insira seu email para receber um link de acesso seguro.
      </p>

      <form class="portal-auth-form" @submit.prevent="handleLogin">
        <div class="p-field">
          <label class="p-field-label" for="portal-email">Email</label>
          <input
            id="portal-email"
            v-model="email"
            type="email"
            class="p-field-input"
            placeholder="seuemail@empresa.com"
            autocomplete="email"
            required
          />
        </div>

        <div v-if="error" class="portal-alert portal-alert--error">{{ error }}</div>

        <button
          type="submit"
          class="p-btn p-btn--primary p-btn--full p-btn--lg"
          :disabled="loading"
        >
          <span v-if="loading" class="p-spinner" />
          {{ loading ? 'Enviando...' : 'Enviar link de acesso' }}
        </button>
      </form>
    </div>
  </div>
</template>
