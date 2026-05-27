<script setup lang="ts">
definePageMeta({ layout: 'default' })
</script>

<template>
  <div>
    <div class="page-header">
      <div>
        <h1 class="page-title">Configurações</h1>
        <p class="page-subtitle">Gerencie sua agência e preferências da conta.</p>
      </div>
      <button class="z-btn z-btn--primary z-btn--md">Salvar Alterações</button>
    </div>

    <div style="display: grid; grid-template-columns: 240px 1fr; gap: var(--z-space-8); align-items: start;">
      <!-- Settings nav -->
      <nav style="display: flex; flex-direction: column; gap: var(--z-space-1);">
        <a href="#agency" class="sidebar-link sidebar-link--active">Agência</a>
        <a href="#account" class="sidebar-link">Minha Conta</a>
        <a href="#billing" class="sidebar-link">Plano & Cobrança</a>
        <a href="#notifications" class="sidebar-link">Notificações</a>
        <a href="#integrations" class="sidebar-link">Integrações</a>
        <div class="z-divider" style="margin: var(--z-space-2) 0;" />
        <a href="#danger" class="sidebar-link" style="color: var(--z-danger);">Zona de Perigo</a>
      </nav>

      <!-- Settings content -->
      <div style="display: flex; flex-direction: column; gap: var(--z-space-6);">
        <!-- Agency section -->
        <section id="agency" class="z-card z-card--default" style="padding: var(--z-space-6);">
          <h2 style="font-size: var(--z-text-lg); font-weight: var(--z-font-semibold); margin-bottom: var(--z-space-5);">
            Dados da Agência
          </h2>
          <div style="display: grid; grid-template-columns: 1fr 1fr; gap: var(--z-space-4);">
            <div class="z-field">
              <label class="z-field__label">Nome da Agência</label>
              <div class="z-field__wrapper">
                <input class="z-field__input z-field__input--md" type="text" placeholder="Minha Agência" />
              </div>
            </div>
            <div class="z-field">
              <label class="z-field__label">CNPJ</label>
              <div class="z-field__wrapper">
                <input class="z-field__input z-field__input--md" type="text" placeholder="00.000.000/0001-00" />
              </div>
            </div>
            <div class="z-field">
              <label class="z-field__label">E-mail de Contato</label>
              <div class="z-field__wrapper">
                <input class="z-field__input z-field__input--md" type="email" placeholder="contato@agencia.com" />
              </div>
            </div>
            <div class="z-field">
              <label class="z-field__label">Telefone</label>
              <div class="z-field__wrapper">
                <input class="z-field__input z-field__input--md" type="tel" placeholder="(11) 9 0000-0000" />
              </div>
            </div>
          </div>
        </section>

        <!-- Danger zone -->
        <section id="danger" class="z-card z-card--bordered" style="padding: var(--z-space-6); border-color: rgba(239,68,68,0.3); background: var(--z-danger-muted);">
          <h2 style="font-size: var(--z-text-lg); font-weight: var(--z-font-semibold); color: var(--z-danger); margin-bottom: var(--z-space-2);">
            Zona de Perigo
          </h2>
          <p style="font-size: var(--z-text-sm); color: var(--z-text-muted); margin-bottom: var(--z-space-4);">
            Essas ações são irreversíveis. Proceda com extrema cautela.
          </p>
          <button class="z-btn z-btn--danger z-btn--md">Excluir Agência</button>
        </section>
      </div>
    </div>
  </div>
</template>
