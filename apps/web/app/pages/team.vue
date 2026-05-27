<script setup lang="ts">
definePageMeta({ layout: 'default' })

const members = [
  { id: '1', name: 'Alice Lima', email: 'alice@agencia.com', role: 'agency_admin', status: 'active', cost: 'R$ 120/h', initials: 'AL' },
  { id: '2', name: 'Bruno Melo', email: 'bruno@agencia.com', role: 'agency_member', status: 'active', cost: 'R$ 80/h', initials: 'BM' },
  { id: '3', name: 'Carla Ramos', email: 'carla@agencia.com', role: 'agency_member', status: 'active', cost: 'R$ 95/h', initials: 'CR' },
  { id: '4', name: 'Diego Souza', email: 'diego@agencia.com', role: 'agency_member', status: 'inactive', cost: 'R$ 70/h', initials: 'DS' },
]

const roleLabel: Record<string, string> = {
  agency_admin: 'Administrador',
  agency_member: 'Membro',
  client: 'Cliente',
}
</script>

<template>
  <div>
    <div class="page-header">
      <div>
        <h1 class="page-title">Equipe</h1>
        <p class="page-subtitle">{{ members.filter(m => m.status === 'active').length }} membros ativos.</p>
      </div>
      <button class="z-btn z-btn--primary z-btn--md">+ Convidar Membro</button>
    </div>

    <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: var(--z-space-4);">
      <div
        v-for="member in members"
        :key="member.id"
        class="z-card z-card--default"
        style="padding: var(--z-space-5);"
      >
        <div style="display: flex; align-items: center; gap: var(--z-space-4); margin-bottom: var(--z-space-4);">
          <div class="z-avatar z-avatar--xl">{{ member.initials }}</div>
          <div style="flex: 1; min-width: 0;">
            <div style="font-weight: var(--z-font-semibold); font-size: var(--z-text-sm); margin-bottom: 2px;">
              {{ member.name }}
            </div>
            <div style="font-size: var(--z-text-xs); color: var(--z-text-muted); overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">
              {{ member.email }}
            </div>
          </div>
        </div>

        <div style="display: flex; align-items: center; justify-content: space-between;">
          <span class="z-badge z-badge--default z-badge--sm" style="display: inline-flex;">
            {{ roleLabel[member.role] }}
          </span>
          <span style="font-size: var(--z-text-xs); font-family: var(--z-font-mono); color: var(--z-text-secondary);">
            {{ member.cost }}
          </span>
        </div>

        <div style="margin-top: var(--z-space-3); padding-top: var(--z-space-3); border-top: 1px solid var(--z-border); display: flex; justify-content: flex-end; gap: var(--z-space-2);">
          <span
            class="z-badge"
            :class="member.status === 'active' ? 'z-badge--success' : 'z-badge--muted'"
            style="display: inline-flex; margin-right: auto;"
          >
            <span class="z-badge__dot" />
            {{ member.status === 'active' ? 'Ativo' : 'Inativo' }}
          </span>
          <button class="z-btn z-btn--ghost z-btn--sm">Editar</button>
        </div>
      </div>
    </div>
  </div>
</template>
