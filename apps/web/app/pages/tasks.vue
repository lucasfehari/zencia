<script setup lang="ts">
definePageMeta({ layout: 'default' })

const tasks = [
  { id: '1', title: 'Criar identidade visual do cliente XYZ', project: 'Rebranding Alpha', status: 'in_progress', priority: 'high', due: '2025-06-10' },
  { id: '2', title: 'Redigir copy para campanha de lançamento', project: 'Campanha Verão 2025', status: 'todo', priority: 'medium', due: '2025-06-15' },
  { id: '3', title: 'Editar vídeo institucional', project: 'Campanha Verão 2025', status: 'review', priority: 'high', due: '2025-06-08' },
  { id: '4', title: 'Configurar automações de e-mail', project: 'Site Institucional', status: 'todo', priority: 'low', due: '2025-07-01' },
  { id: '5', title: 'Relatório de performance mensal', project: 'Gestão de Redes Sociais', status: 'done', priority: 'medium', due: '2025-05-31' },
]

const statusVariant: Record<string, string> = {
  todo: 'default',
  in_progress: 'info',
  review: 'warning',
  done: 'success',
  blocked: 'danger',
}
const statusLabel: Record<string, string> = {
  todo: 'A Fazer',
  in_progress: 'Em Andamento',
  review: 'Em Revisão',
  done: 'Concluído',
  blocked: 'Bloqueado',
}
const priorityVariant: Record<string, string> = {
  low: 'muted',
  medium: 'info',
  high: 'warning',
  urgent: 'danger',
}
const priorityLabel: Record<string, string> = {
  low: 'Baixa',
  medium: 'Média',
  high: 'Alta',
  urgent: 'Urgente',
}
</script>

<template>
  <div>
    <div class="page-header">
      <div>
        <h1 class="page-title">Minhas Tarefas</h1>
        <p class="page-subtitle">{{ tasks.filter(t => t.status !== 'done').length }} tarefas ativas.</p>
      </div>
      <button class="z-btn z-btn--primary z-btn--md">+ Nova Tarefa</button>
    </div>

    <div class="z-table-wrap">
      <table class="z-table">
        <thead>
          <tr>
            <th>Tarefa</th>
            <th>Projeto</th>
            <th>Prioridade</th>
            <th>Status</th>
            <th>Prazo</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="task in tasks" :key="task.id">
            <td>
              <span :style="task.status === 'done' ? 'text-decoration: line-through; color: var(--z-text-muted);' : ''">
                {{ task.title }}
              </span>
            </td>
            <td style="color: var(--z-text-muted); font-size: var(--z-text-xs);">{{ task.project }}</td>
            <td>
              <span class="z-badge" :class="`z-badge--${priorityVariant[task.priority]} z-badge--sm`" style="display: inline-flex;">
                {{ priorityLabel[task.priority] }}
              </span>
            </td>
            <td>
              <span class="z-badge" :class="`z-badge--${statusVariant[task.status]} z-badge--sm`" style="display: inline-flex;">
                <span class="z-badge__dot" />
                {{ statusLabel[task.status] }}
              </span>
            </td>
            <td style="font-size: var(--z-text-xs); color: var(--z-text-secondary);">
              {{ new Date(task.due).toLocaleDateString('pt-BR') }}
            </td>
            <td>
              <div style="display: flex; gap: var(--z-space-2); justify-content: flex-end;">
                <button class="z-btn z-btn--ghost z-btn--sm z-btn--icon" title="Iniciar timer">⏱</button>
                <button class="z-btn z-btn--ghost z-btn--sm">Ver</button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>
