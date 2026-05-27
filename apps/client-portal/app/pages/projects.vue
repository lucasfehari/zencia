<script setup lang="ts">
definePageMeta({ layout: 'default' })

const projects = [
  {
    id: '1',
    name: 'Social Media Nike Brasil',
    status: 'Em andamento',
    tasks_done: 12,
    tasks_total: 18,
    last_update: '27/05/2025',
  },
]
</script>

<template>
  <div>
    <h1 style="font-size: var(--z-text-2xl); font-weight: 700; letter-spacing: -0.02em; margin-bottom: var(--z-space-2);">
      Projetos
    </h1>
    <p style="font-size: var(--z-text-sm); color: var(--z-text-muted); margin-bottom: var(--z-space-8);">
      Acompanhe o andamento dos seus projetos.
    </p>

    <div v-for="project in projects" :key="project.id" class="portal-section">
      <div class="portal-section-header">
        <span class="portal-section-title">{{ project.name }}</span>
        <span class="p-badge p-badge--approved">
          <span class="p-badge-dot" />
          {{ project.status }}
        </span>
      </div>
      <div style="padding: var(--z-space-6);">
        <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: var(--z-space-2);">
          <span style="font-size: var(--z-text-sm); color: var(--z-text-muted);">Progresso</span>
          <span style="font-size: var(--z-text-sm); font-weight: 600;">{{ project.tasks_done }}/{{ project.tasks_total }} tarefas</span>
        </div>
        <div style="height: 6px; background: var(--z-bg-elevated); border-radius: 9999px; overflow: hidden;">
          <div
            style="height: 100%; background: var(--z-accent); border-radius: 9999px; transition: width 500ms ease;"
            :style="{ width: `${(project.tasks_done / project.tasks_total) * 100}%` }"
          />
        </div>
        <p style="font-size: var(--z-text-xs); color: var(--z-text-muted); margin-top: var(--z-space-3);">
          Última atualização: {{ project.last_update }}
        </p>
      </div>
    </div>
  </div>
</template>
