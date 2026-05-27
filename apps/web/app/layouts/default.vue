<script setup lang="ts">
import { ref, computed } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()
const collapsed = ref(false)

const navItems = [
  {
    section: 'Principal',
    links: [
      { to: '/dashboard', icon: '⬡', label: 'Dashboard' },
      { to: '/projects', icon: '◈', label: 'Projetos' },
      { to: '/tasks', icon: '✦', label: 'Tarefas' },
      { to: '/kanban', icon: '⊞', label: 'Kanban' },
    ],
  },
  {
    section: 'Negócios',
    links: [
      { to: '/clients', icon: '◉', label: 'Clientes' },
      { to: '/financial', icon: '◎', label: 'Financeiro' },
      { to: '/approvals', icon: '◇', label: 'Aprovações' },
    ],
  },
  {
    section: 'Configurações',
    links: [
      { to: '/workflows', icon: '⟡', label: 'Workflows' },
      { to: '/team', icon: '⬟', label: 'Equipe' },
      { to: '/settings', icon: '◦', label: 'Configurações' },
    ],
  },
]

const pageTitle = computed(() => {
  const map: Record<string, string> = {
    '/dashboard':  'Dashboard',
    '/projects':   'Projetos',
    '/tasks':      'Minhas Tarefas',
    '/kanban':     'Kanban',
    '/clients':    'Clientes',
    '/financial':  'Financeiro',
    '/approvals':  'Aprovações',
    '/workflows':  'Workflows',
    '/team':       'Equipe',
    '/settings':   'Configurações',
  }
  return map[route.path] ?? 'Zencia'
})
</script>

<template>
  <div class="app-layout" :class="{ 'app-layout--collapsed': collapsed }">
    <!-- Sidebar -->
    <aside class="sidebar">
      <NuxtLink to="/dashboard" class="sidebar-logo">
        <div class="sidebar-logo-mark">Z</div>
        <span v-if="!collapsed" class="sidebar-logo-text">Zencia</span>
      </NuxtLink>

      <nav class="sidebar-nav">
        <div v-for="group in navItems" :key="group.section" class="sidebar-section">
          <div v-if="!collapsed" class="sidebar-section-label">{{ group.section }}</div>
          <NuxtLink
            v-for="link in group.links"
            :key="link.to"
            :to="link.to"
            class="sidebar-link"
          >
            <span class="sidebar-link-icon">{{ link.icon }}</span>
            <span v-if="!collapsed">{{ link.label }}</span>
          </NuxtLink>
        </div>
      </nav>

      <div class="sidebar-footer">
        <button
          class="sidebar-link z-w-full"
          style="border: none; cursor: pointer; background: none; font-family: inherit;"
          @click="collapsed = !collapsed"
          :title="collapsed ? 'Expandir menu' : 'Recolher menu'"
        >
          <span class="sidebar-link-icon">{{ collapsed ? '→' : '←' }}</span>
          <span v-if="!collapsed">Recolher</span>
        </button>
      </div>
    </aside>

    <!-- Main -->
    <main class="app-main">
      <header class="topbar">
        <span class="topbar-title">{{ pageTitle }}</span>
        <div class="topbar-actions">
          <div class="timer-widget">
            <span class="timer-dot" />
            <span>00:00:00</span>
          </div>
          <div class="z-avatar" title="Perfil">A</div>
        </div>
      </header>

      <div class="app-content">
        <slot />
      </div>
    </main>
  </div>
</template>
