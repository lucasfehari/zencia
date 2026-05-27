<script setup lang="ts">
definePageMeta({ layout: 'default' })

const stats = [
  { label: 'Projetos Ativos', value: '12', change: '+2', dir: 'up' },
  { label: 'Tarefas Pendentes', value: '47', change: '-5', dir: 'down' },
  { label: 'Receita do Mês', value: 'R$ 38.4k', change: '+18%', dir: 'up' },
  { label: 'Taxa de Aprovação', value: '94%', change: '+3%', dir: 'up' },
]
</script>

<template>
  <div>
    <div class="page-header">
      <div>
        <h1 class="page-title">Dashboard</h1>
        <p class="page-subtitle">Visão geral da sua agência hoje.</p>
      </div>
      <button class="z-btn z-btn--primary z-btn--md">+ Novo Projeto</button>
    </div>

    <!-- Stats -->
    <div class="stats-grid">
      <div
        v-for="stat in stats"
        :key="stat.label"
        class="stat-card"
      >
        <div class="stat-label">{{ stat.label }}</div>
        <div class="stat-value">{{ stat.value }}</div>
        <div class="stat-change" :class="stat.dir === 'up' ? 'stat-change--up' : 'stat-change--down'">
          <span>{{ stat.dir === 'up' ? '↑' : '↓' }}</span>
          <span>{{ stat.change }} este mês</span>
        </div>
      </div>
    </div>

    <!-- Recent Activity -->
    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: var(--z-space-6);">
      <div class="z-card z-card--default" style="padding: var(--z-space-6);">
        <h2 style="font-size: var(--z-text-base); font-weight: var(--z-font-semibold); margin-bottom: var(--z-space-4);">
          Tarefas Recentes
        </h2>
        <div class="empty-state" style="padding: var(--z-space-8);">
          <div class="empty-state-icon">✦</div>
          <p class="empty-state-title">Tudo em dia</p>
          <p class="empty-state-desc">Nenhuma tarefa urgente no momento.</p>
        </div>
      </div>

      <div class="z-card z-card--default" style="padding: var(--z-space-6);">
        <h2 style="font-size: var(--z-text-base); font-weight: var(--z-font-semibold); margin-bottom: var(--z-space-4);">
          Aprovações Pendentes
        </h2>
        <div class="empty-state" style="padding: var(--z-space-8);">
          <div class="empty-state-icon">◇</div>
          <p class="empty-state-title">Sem pendências</p>
          <p class="empty-state-desc">Nenhum item aguardando aprovação.</p>
        </div>
      </div>
    </div>
  </div>
</template>
