<script setup lang="ts">
definePageMeta({ layout: 'default' })

// Mock data — substituir por fetch real
const columns = [
  {
    id: 'todo',
    name: 'A Fazer',
    color: '#54546A',
    tasks: [
      { id: '1', title: 'Criar identidade visual do cliente XYZ', priority: 'high', assignee: 'AL' },
      { id: '2', title: 'Redigir copy para campanha de lançamento', priority: 'medium', assignee: 'BM' },
    ],
  },
  {
    id: 'in_progress',
    name: 'Em Andamento',
    color: '#3B82F6',
    tasks: [
      { id: '3', title: 'Desenvolver landing page do produto', priority: 'urgent', assignee: 'CR' },
      { id: '4', title: 'Editar vídeo institucional', priority: 'high', assignee: 'DS' },
      { id: '5', title: 'Configurar campanhas Google Ads', priority: 'medium', assignee: 'AL' },
    ],
  },
  {
    id: 'review',
    name: 'Em Revisão',
    color: '#F59E0B',
    tasks: [
      { id: '6', title: 'Aprovar arte do banner para redes sociais', priority: 'high', assignee: 'BM' },
    ],
  },
  {
    id: 'done',
    name: 'Concluído',
    color: '#10B981',
    tasks: [
      { id: '7', title: 'Entrega do relatório mensal', priority: 'low', assignee: 'CR' },
      { id: '8', title: 'Reunião de alinhamento com cliente', priority: 'medium', assignee: 'AL' },
    ],
  },
]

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
  <div style="display: flex; flex-direction: column; height: 100%;">
    <div class="page-header">
      <div>
        <h1 class="page-title">Kanban</h1>
        <p class="page-subtitle">Arraste as tarefas entre colunas para atualizar o status.</p>
      </div>
      <button class="z-btn z-btn--primary z-btn--md">+ Nova Tarefa</button>
    </div>

    <div class="kanban-board">
      <div
        v-for="col in columns"
        :key="col.id"
        class="kanban-column"
      >
        <div class="kanban-column-header">
          <div class="kanban-column-name">
            <span class="kanban-column-dot" :style="{ background: col.color }" />
            {{ col.name }}
          </div>
          <span class="kanban-column-count">{{ col.tasks.length }}</span>
        </div>

        <div class="kanban-cards">
          <div
            v-for="task in col.tasks"
            :key="task.id"
            class="kanban-card"
          >
            <div class="kanban-card-title">{{ task.title }}</div>
            <div class="kanban-card-meta">
              <span
                class="z-badge"
                :class="`z-badge--${priorityVariant[task.priority]} z-badge--sm`"
              >
                {{ priorityLabel[task.priority] }}
              </span>
              <div class="z-avatar z-avatar--sm">{{ task.assignee }}</div>
            </div>
          </div>

          <button
            class="z-btn z-btn--ghost z-btn--sm z-btn--full"
            style="margin-top: var(--z-space-1); justify-content: flex-start; color: var(--z-text-muted);"
          >
            + Adicionar tarefa
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
