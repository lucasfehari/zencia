<script setup lang="ts">
import { ref, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'

const route  = useRoute()
const router = useRouter()

// Na prática, seria carregado via cookie/sessionStorage
const clientName = ref('João Silva')
const agencyName = ref('Agência Demo')

function logout() {
  // Limpar token e redirecionar para login
  if (typeof localStorage !== 'undefined') {
    localStorage.removeItem('portal_token')
  }
  router.push('/login')
}
</script>

<template>
  <div class="portal-layout">
    <header class="portal-header">
      <NuxtLink to="/" class="portal-logo">
        <span class="portal-logo-dot" />
        Zencia
      </NuxtLink>

      <div class="portal-header-right">
        <span>{{ agencyName }}</span>
        <span style="color: var(--z-border)">|</span>
        <span style="color: var(--z-text-primary); font-weight: 500">{{ clientName }}</span>
        <button
          style="background: none; border: none; cursor: pointer; font-size: var(--z-text-sm); color: var(--z-text-muted); font-family: inherit;"
          @click="logout"
        >
          Sair
        </button>
      </div>
    </header>

    <div class="portal-content">
      <nav class="portal-nav">
        <NuxtLink to="/approvals" class="portal-nav-link">Aprovações</NuxtLink>
        <NuxtLink to="/invoices"  class="portal-nav-link">Faturas</NuxtLink>
        <NuxtLink to="/projects"  class="portal-nav-link">Projetos</NuxtLink>
      </nav>

      <slot />
    </div>
  </div>
</template>
