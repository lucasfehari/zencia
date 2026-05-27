<script setup lang="ts">
definePageMeta({ layout: 'default' })
</script>

<template>
  <div>
    <div class="page-header">
      <div>
        <h1 class="page-title">Aprovações</h1>
        <p class="page-subtitle">Itens aguardando revisão dos clientes.</p>
      </div>
    </div>

    <div class="empty-state">
      <div class="empty-state-icon">◇</div>
      <p class="empty-state-title">Nenhuma aprovação pendente</p>
      <p class="empty-state-desc">
        Quando você enviar materiais para aprovação de clientes, eles aparecerão aqui.
      </p>
      <button class="z-btn z-btn--secondary z-btn--md" style="margin-top: var(--z-space-2);">
        Ver histórico
      </button>
    </div>
  </div>
</template>
