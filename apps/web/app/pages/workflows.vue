<script setup lang="ts">
definePageMeta({ layout: 'default' })

const workflows = [
  {
    id: '1',
    name: 'Produção de Conteúdo',
    description: 'Fluxo padrão para criação de posts e artigos.',
    is_template: true,
    steps: [
      { name: 'Briefing', color: '#3B82F6' },
      { name: 'Redação', color: '#8B5CF6' },
      { name: 'Revisão Interna', color: '#F59E0B' },
      { name: 'Aprovação Cliente', color: '#EF4444' },
      { name: 'Publicação', color: '#10B981' },
    ],
  },
  {
    id: '2',
    name: 'Design Gráfico',
    description: 'Processo de criação de peças visuais e identidades.',
    is_template: false,
    steps: [
      { name: 'Briefing', color: '#3B82F6' },
      { name: 'Conceito', color: '#8B5CF6' },
      { name: 'Execução', color: '#F59E0B' },
      { name: 'Ajustes', color: '#EF4444' },
      { name: 'Entrega', color: '#10B981' },
    ],
  },
]
</script>

<template>
  <div>
    <div class="page-header">
      <div>
        <h1 class="page-title">Workflows</h1>
        <p class="page-subtitle">Modelos de processo para seus projetos.</p>
      </div>
      <button class="z-btn z-btn--primary z-btn--md">+ Novo Workflow</button>
    </div>

    <div style="display: flex; flex-direction: column; gap: var(--z-space-4);">
      <div
        v-for="wf in workflows"
        :key="wf.id"
        class="z-card z-card--default z-card--hoverable"
        style="padding: var(--z-space-5);"
      >
        <div style="display: flex; align-items: flex-start; justify-content: space-between; margin-bottom: var(--z-space-3);">
          <div>
            <div style="display: flex; align-items: center; gap: var(--z-space-2); margin-bottom: var(--z-space-1);">
              <h3 style="font-size: var(--z-text-base); font-weight: var(--z-font-semibold);">{{ wf.name }}</h3>
              <span v-if="wf.is_template" class="z-badge z-badge--accent z-badge--sm" style="display: inline-flex;">Template</span>
            </div>
            <p style="font-size: var(--z-text-xs); color: var(--z-text-muted);">{{ wf.description }}</p>
          </div>
          <div style="display: flex; gap: var(--z-space-2);">
            <button class="z-btn z-btn--ghost z-btn--sm">Editar</button>
            <button class="z-btn z-btn--secondary z-btn--sm">Usar</button>
          </div>
        </div>

        <!-- Steps -->
        <div style="display: flex; align-items: center; gap: var(--z-space-2); flex-wrap: wrap; margin-top: var(--z-space-3);">
          <template v-for="(step, index) in wf.steps" :key="step.name">
            <div
              style="display: flex; align-items: center; gap: var(--z-space-1); padding: 4px var(--z-space-3); border-radius: var(--z-radius-full); font-size: var(--z-text-xs); font-weight: var(--z-font-medium);"
              :style="{ background: step.color + '20', color: step.color, border: `1px solid ${step.color}40` }"
            >
              <span
                style="width: 6px; height: 6px; border-radius: 50%; flex-shrink: 0;"
                :style="{ background: step.color }"
              />
              {{ step.name }}
            </div>
            <span v-if="index < wf.steps.length - 1" style="color: var(--z-text-muted); font-size: var(--z-text-xs);">→</span>
          </template>
        </div>
      </div>
    </div>
  </div>
</template>
