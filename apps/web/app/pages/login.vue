<script setup lang="ts">
definePageMeta({ layout: 'auth' })
</script>

<template>
  <div class="auth-card">
    <div class="auth-logo">
      <div class="auth-logo-dot" />
      Zencia
    </div>
    <p class="auth-subtitle">Entre na sua conta para continuar.</p>

    <form class="auth-form" @submit.prevent>
      <div class="z-field">
        <label class="z-field__label">E-mail</label>
        <div class="z-field__wrapper">
          <input
            class="z-field__input z-field__input--md"
            type="email"
            placeholder="seu@email.com"
            autocomplete="email"
          />
        </div>
      </div>

      <div class="z-field">
        <label class="z-field__label">Senha</label>
        <div class="z-field__wrapper">
          <input
            class="z-field__input z-field__input--md"
            type="password"
            placeholder="••••••••"
            autocomplete="current-password"
          />
        </div>
      </div>

      <button
        type="submit"
        class="z-btn z-btn--primary z-btn--md z-btn--full"
        style="margin-top: 0.5rem;"
      >
        Entrar
      </button>
    </form>
  </div>
</template>
