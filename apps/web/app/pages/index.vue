<script setup lang="ts">
import { navigateTo } from '#app'
definePageMeta({ layout: false })
await navigateTo('/login', { redirectCode: 302 })
</script>

<template>
  <div />
</template>
