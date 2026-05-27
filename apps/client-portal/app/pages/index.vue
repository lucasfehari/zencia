<script setup lang="ts">
// Página index do portal: redireciona para /approvals
import { navigateTo } from '#app'
navigateTo('/approvals', { redirectCode: 301 })
</script>

<template>
  <div />
</template>
