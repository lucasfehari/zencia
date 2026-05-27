<script setup lang="ts">
definePageMeta({ layout: 'default' })

const clients = [
  { id: '1', name: 'Empresa Alpha Ltda', contact: 'João Silva', email: 'joao@alpha.com', status: 'active', projects: 3 },
  { id: '2', name: 'Beta Corp', contact: 'Maria Santos', email: 'maria@beta.com', status: 'active', projects: 1 },
  { id: '3', name: 'Gama Soluções', contact: 'Pedro Costa', email: 'pedro@gama.com', status: 'prospect', projects: 0 },
  { id: '4', name: 'Delta Serviços', contact: 'Ana Oliveira', email: 'ana@delta.com', status: 'inactive', projects: 2 },
]

const statusVariant: Record<string, string> = {
  active: 'success',
  prospect: 'warning',
  inactive: 'muted',
}

const statusLabel: Record<string, string> = {
  active: 'Ativo',
  prospect: 'Prospecto',
  inactive: 'Inativo',
}
</script>

<template>
  <div>
    <div class="page-header">
      <div>
        <h1 class="page-title">Clientes</h1>
        <p class="page-subtitle">Gerencie todos os seus clientes e contatos.</p>
      </div>
      <button class="z-btn z-btn--primary z-btn--md">+ Novo Cliente</button>
    </div>

    <div class="z-table-wrap">
      <table class="z-table">
        <thead>
          <tr>
            <th>Nome</th>
            <th>Contato</th>
            <th>E-mail</th>
            <th>Status</th>
            <th>Projetos</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="client in clients" :key="client.id">
            <td>
              <div style="display: flex; align-items: center; gap: var(--z-space-3);">
                <div class="z-avatar">{{ client.name[0] }}</div>
                <span style="font-weight: var(--z-font-medium);">{{ client.name }}</span>
              </div>
            </td>
            <td style="color: var(--z-text-secondary);">{{ client.contact }}</td>
            <td style="color: var(--z-text-muted); font-family: var(--z-font-mono); font-size: var(--z-text-xs);">
              {{ client.email }}
            </td>
            <td>
              <span
                class="z-badge"
                :class="`z-badge--${statusVariant[client.status]} z-badge--sm`"
                style="display: inline-flex;"
              >
                <span class="z-badge__dot" />
                {{ statusLabel[client.status] }}
              </span>
            </td>
            <td style="color: var(--z-text-secondary);">{{ client.projects }}</td>
            <td>
              <div style="display: flex; gap: var(--z-space-2); justify-content: flex-end;">
                <button class="z-btn z-btn--ghost z-btn--sm">Ver</button>
                <button class="z-btn z-btn--secondary z-btn--sm">Editar</button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>
