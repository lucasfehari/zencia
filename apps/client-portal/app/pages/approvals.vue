<script setup lang="ts">
import { ref } from 'vue'

definePageMeta({ layout: 'default' })

interface Approval {
  id: string
  title: string
  project: string
  version: number
  status: 'pending' | 'approved' | 'rejected'
  created_at: string
  assets: { id: string; name: string; type: string }[]
}

const approvals = ref<Approval[]>([
  {
    id: '1',
    title: 'Post Instagram — Campanha Junho',
    project: 'Social Media Nike',
    version: 2,
    status: 'pending',
    created_at: '2025-06-01',
    assets: [
      { id: 'a1', name: 'story_1.jpg', type: 'image' },
      { id: 'a2', name: 'feed_1.jpg',  type: 'image' },
      { id: 'a3', name: 'feed_2.jpg',  type: 'image' },
    ],
  },
])

const comments = ref<Record<string, string>>({})
const loading  = ref<Record<string, boolean>>({})
const done     = ref<Record<string, 'approved' | 'rejected'>>({})

async function approve(id: string) {
  loading.value[id] = true
  await new Promise(r => setTimeout(r, 800))
  done.value[id] = 'approved'
  loading.value[id] = false
}

async function reject(id: string) {
  if (!comments.value[id]?.trim()) {
    alert('Por favor, informe o motivo da recusa antes de rejeitar.')
    return
  }
  loading.value[id] = true
  await new Promise(r => setTimeout(r, 800))
  done.value[id] = 'rejected'
  loading.value[id] = false
}

const statusLabel = {
  pending:  'Aguardando',
  approved: 'Aprovado',
  rejected: 'Recusado',
}
</script>

<template>
  <div>
    <h1 style="font-size: var(--z-text-2xl); font-weight: 700; letter-spacing: -0.02em; margin-bottom: var(--z-space-2);">
      Aprovações
    </h1>
    <p style="font-size: var(--z-text-sm); color: var(--z-text-muted); margin-bottom: var(--z-space-8);">
      Revise e aprove os materiais preparados pela agência.
    </p>

    <!-- Empty -->
    <div v-if="approvals.length === 0" class="portal-success" style="padding: var(--z-space-16);">
      <div class="portal-success-icon">✦</div>
      <p class="portal-success-title">Tudo aprovado!</p>
      <p class="portal-success-desc">Não há itens pendentes de aprovação no momento.</p>
    </div>

    <!-- Cards -->
    <div v-for="item in approvals" :key="item.id">
      <!-- Resultado -->
      <div v-if="done[item.id]" class="approval-card" :class="`approval-card--${done[item.id]}`">
        <div class="portal-success" style="padding: var(--z-space-10);">
          <div class="portal-success-icon">{{ done[item.id] === 'approved' ? '✅' : '❌' }}</div>
          <p class="portal-success-title">
            {{ done[item.id] === 'approved' ? 'Material aprovado!' : 'Material recusado.' }}
          </p>
          <p class="portal-success-desc">
            {{ done[item.id] === 'approved'
              ? 'Obrigado! A agência foi notificada e dará continuidade ao projeto.'
              : 'A agência foi notificada sobre a recusa e entrará em contato.' }}
          </p>
        </div>
      </div>

      <!-- Pending / Waiting -->
      <div v-else class="approval-card" :class="`approval-card--${item.status}`">
        <div class="approval-header">
          <div>
            <div class="approval-title">{{ item.title }}</div>
            <div class="approval-meta">
              {{ item.project }} &nbsp;·&nbsp; Versão {{ item.version }} &nbsp;·&nbsp; {{ item.created_at }}
            </div>
          </div>
          <span class="p-badge" :class="`p-badge--${item.status}`">
            <span class="p-badge-dot" />
            {{ statusLabel[item.status] }}
          </span>
        </div>

        <div class="approval-body">
          <!-- Assets -->
          <div class="approval-assets">
            <div
              v-for="asset in item.assets"
              :key="asset.id"
              class="approval-asset"
              :title="asset.name"
            >
              {{ asset.type === 'image' ? '🖼️' : '📄' }}
            </div>
          </div>

          <!-- Actions -->
          <div v-if="item.status === 'pending'" class="approval-actions">
            <div class="approval-comment-field p-field">
              <label class="p-field-label" :for="`comment-${item.id}`">
                Comentário (obrigatório para recusar)
              </label>
              <textarea
                :id="`comment-${item.id}`"
                v-model="comments[item.id]"
                class="p-field-input p-field-textarea"
                placeholder="Deixe um comentário ou solicitação de ajuste..."
              />
            </div>
            <div class="approval-buttons">
              <button
                class="p-btn p-btn--danger"
                :disabled="loading[item.id]"
                @click="reject(item.id)"
              >
                <span v-if="loading[item.id]" class="p-spinner" />
                Recusar
              </button>
              <button
                class="p-btn p-btn--success"
                :disabled="loading[item.id]"
                @click="approve(item.id)"
              >
                <span v-if="loading[item.id]" class="p-spinner" />
                Aprovar
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
