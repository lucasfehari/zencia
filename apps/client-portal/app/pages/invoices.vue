<script setup lang="ts">
import { ref, computed } from 'vue'

definePageMeta({ layout: 'default' })

interface Invoice {
  id: string
  description: string
  amount: string
  due_date: string
  status: 'pending' | 'paid' | 'overdue'
}

const invoices = ref<Invoice[]>([
  { id: '1', description: 'Fee Mensal — Junho/2025',   amount: 'R$ 15.000,00', due_date: '10/06/2025', status: 'paid' },
  { id: '2', description: 'Fee Mensal — Julho/2025',   amount: 'R$ 15.000,00', due_date: '10/07/2025', status: 'pending' },
  { id: '3', description: 'Produção Extra — Landing Page', amount: 'R$ 3.800,00', due_date: '25/06/2025', status: 'overdue' },
])

const totalPaid    = computed(() => invoices.value.filter(i => i.status === 'paid').length)
const totalPending = computed(() => invoices.value.filter(i => i.status !== 'paid').length)

const statusLabel = { pending: 'Pendente', paid: 'Pago', overdue: 'Vencido' }
</script>

<template>
  <div>
    <h1 style="font-size: var(--z-text-2xl); font-weight: 700; letter-spacing: -0.02em; margin-bottom: var(--z-space-2);">
      Faturas
    </h1>
    <p style="font-size: var(--z-text-sm); color: var(--z-text-muted); margin-bottom: var(--z-space-8);">
      Histórico de cobranças da agência.
    </p>

    <!-- Summary -->
    <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: var(--z-space-4); margin-bottom: var(--z-space-8);">
      <div style="background: var(--z-bg-surface); border: 1px solid var(--z-border); border-radius: 12px; padding: var(--z-space-5) var(--z-space-6);">
        <div style="font-size: var(--z-text-xs); font-weight: 600; color: var(--z-text-muted); text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: var(--z-space-2);">Total de Faturas</div>
        <div style="font-size: var(--z-text-3xl); font-weight: 800; letter-spacing: -0.02em;">{{ invoices.length }}</div>
      </div>
      <div style="background: var(--z-bg-surface); border: 1px solid rgba(16, 185, 129, 0.3); border-radius: 12px; padding: var(--z-space-5) var(--z-space-6);">
        <div style="font-size: var(--z-text-xs); font-weight: 600; color: var(--z-text-muted); text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: var(--z-space-2);">Pagas</div>
        <div style="font-size: var(--z-text-3xl); font-weight: 800; letter-spacing: -0.02em; color: var(--z-success);">{{ totalPaid }}</div>
      </div>
      <div style="background: var(--z-bg-surface); border: 1px solid rgba(245, 158, 11, 0.3); border-radius: 12px; padding: var(--z-space-5) var(--z-space-6);">
        <div style="font-size: var(--z-text-xs); font-weight: 600; color: var(--z-text-muted); text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: var(--z-space-2);">Pendentes</div>
        <div style="font-size: var(--z-text-3xl); font-weight: 800; letter-spacing: -0.02em; color: var(--z-warning);">{{ totalPending }}</div>
      </div>
    </div>

    <!-- List -->
    <div class="portal-section">
      <div class="portal-section-header">
        <span class="portal-section-title">Histórico de Cobranças</span>
      </div>
      <div v-for="invoice in invoices" :key="invoice.id" class="invoice-item">
        <div class="invoice-item-info">
          <div class="invoice-item-title">{{ invoice.description }}</div>
          <div class="invoice-item-date">Vencimento: {{ invoice.due_date }}</div>
        </div>
        <div style="display: flex; align-items: center; gap: var(--z-space-4);">
          <div class="invoice-item-amount">{{ invoice.amount }}</div>
          <span class="p-badge" :class="`p-badge--${invoice.status}`">
            <span class="p-badge-dot" />
            {{ statusLabel[invoice.status] }}
          </span>
        </div>
      </div>
    </div>
  </div>
</template>
