<script setup lang="ts">
definePageMeta({ layout: 'default' })

const projects = [
  {
    id: '1',
    name: 'Rebranding Alpha Corp',
    client: 'Empresa Alpha Ltda',
    status: 'active',
    progress: 65,
    due: '2025-07-15',
    team: ['AL', 'BM', 'CR'],
  },
  {
    id: '2',
    name: 'Campanha Verão 2025',
    client: 'Beta Corp',
    status: 'active',
    progress: 30,
    due: '2025-06-30',
    team: ['DS', 'AL'],
  },
  {
    id: '3',
    name: 'Site Institucional',
    client: 'Gama Soluções',
    status: 'draft',
    progress: 0,
    due: '2025-08-01',
    team: ['BM'],
  },
  {
    id: '4',
    name: 'Gestão de Redes Sociais',
    client: 'Delta Serviços',
    status: 'paused',
    progress: 50,
    due: '2025-12-31',
    team: ['CR', 'DS'],
  },
]

const statusVariant: Record<string, string> = {
  draft: 'muted',
  active: 'success',
  paused: 'warning',
  completed: 'accent',
  cancelled: 'danger',
}

const statusLabel: Record<string, string> = {
  draft: 'Rascunho',
  active: 'Ativo',
  paused: 'Pausado',
  completed: 'Concluído',
  cancelled: 'Cancelado',
}
</script>

<template>
  <div>
    <div class="page-header">
      <div>
        <h1 class="page-title">Projetos</h1>
        <p class="page-subtitle">{{ projects.length }} projetos no total.</p>
      </div>
      <button class="z-btn z-btn--primary z-btn--md">+ Novo Projeto</button>
    </div>

    <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(340px, 1fr)); gap: var(--z-space-4);">
      <div
        v-for="project in projects"
        :key="project.id"
        class="z-card z-card--default z-card--hoverable"
        style="padding: var(--z-space-5); cursor: pointer;"
      >
        <div style="display: flex; align-items: flex-start; justify-content: space-between; margin-bottom: var(--z-space-3);">
          <h3 style="font-size: var(--z-text-base); font-weight: var(--z-font-semibold); line-height: var(--z-leading-tight);">
            {{ project.name }}
          </h3>
          <span
            class="z-badge"
            :class="`z-badge--${statusVariant[project.status]} z-badge--sm`"
            style="display: inline-flex; flex-shrink: 0; margin-left: var(--z-space-3);"
          >
            {{ statusLabel[project.status] }}
          </span>
        </div>

        <p style="font-size: var(--z-text-xs); color: var(--z-text-muted); margin-bottom: var(--z-space-4);">
          {{ project.client }}
        </p>

        <!-- Progress -->
        <div style="margin-bottom: var(--z-space-4);">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: var(--z-space-2);">
            <span style="font-size: var(--z-text-xs); color: var(--z-text-muted);">Progresso</span>
            <span style="font-size: var(--z-text-xs); font-weight: var(--z-font-semibold); color: var(--z-text-secondary);">
              {{ project.progress }}%
            </span>
          </div>
          <div class="z-progress">
            <div
              class="z-progress-bar"
              :class="project.progress === 100 ? 'z-progress-bar--success' : ''"
              :style="{ width: project.progress + '%' }"
            />
          </div>
        </div>

        <div style="display: flex; align-items: center; justify-content: space-between;">
          <!-- Team avatars -->
          <div style="display: flex; gap: -4px;">
            <div
              v-for="member in project.team"
              :key="member"
              class="z-avatar z-avatar--sm"
              :title="member"
              style="margin-left: -4px; first:margin-left:0; border: 2px solid var(--z-bg-surface);"
            >
              {{ member }}
            </div>
          </div>
          <span style="font-size: var(--z-text-xs); color: var(--z-text-muted);">
            Prazo: {{ new Date(project.due).toLocaleDateString('pt-BR') }}
          </span>
        </div>
      </div>
    </div>
  </div>
</template>
