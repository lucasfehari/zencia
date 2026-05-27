<script setup lang="ts">
definePageMeta({ layout: 'default' })

const activeTab = ref<'invoices' | 'contracts' | 'profitability'>('invoices')

const invoices = [
  { id: '1', client: 'Empresa Alpha Ltda', amount: 8500, status: 'paid',    due: '2025-05-01', type: 'Retainer' },
  { id: '2', client: 'Beta Corp',          amount: 3200, status: 'pending', due: '2025-06-15', type: 'Projeto' },
  { id: '3', client: 'Gama Soluções',      amount: 5000, status: 'overdue', due: '2025-04-30', type: 'Fee' },
  { id: '4', client: 'Delta Serviços',     amount: 1800, status: 'pending', due: '2025-06-30', type: 'Retainer' },
]

const statusVariant: Record<string, string> = {
  paid: 'success',
  pending: 'warning',
  overdue: 'danger',
  cancelled: 'muted',
}

const statusLabel: Record<string, string> = {
  paid: 'Pago',
  pending: 'Pendente',
  overdue: 'Atrasado',
  cancelled: 'Cancelado',
}

const formatCurrency = (value: number) =>
  value.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' })

const totalPending = computed(() =>
  invoices.filter(i => i.status === 'pending' || i.status === 'overdue').reduce((s, i) => s + i.amount, 0)
)
const totalPaid = computed(() =>
  invoices.filter(i => i.status === 'paid').reduce((s, i) => s + i.amount, 0)
)
</script>

<template>
  <div>
    <div class="page-header">
      <div>
        <h1 class="page-title">Financeiro</h1>
        <p class="page-subtitle">Contratos, faturas e lucratividade.</p>
      </div>
      <button class="z-btn z-btn--primary z-btn--md">+ Nova Fatura</button>
    </div>

    <!-- Summary -->
    <div class="stats-grid" style="margin-bottom: var(--z-space-6);">
      <div class="stat-card">
        <div class="stat-label">A Receber</div>
        <div class="stat-value" style="font-size: var(--z-text-2xl);">{{ formatCurrency(totalPending) }}</div>
        <div class="stat-change stat-change--down">↓ Cobranças pendentes</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Recebido no Mês</div>
        <div class="stat-value" style="font-size: var(--z-text-2xl);">{{ formatCurrency(totalPaid) }}</div>
        <div class="stat-change stat-change--up">↑ Este mês</div>
      </div>
    </div>

    <!-- Tabs -->
    <div class="z-tabs">
      <button class="z-tab" :class="{ 'z-tab--active': activeTab === 'invoices' }" @click="activeTab = 'invoices'">
        Faturas
      </button>
      <button class="z-tab" :class="{ 'z-tab--active': activeTab === 'contracts' }" @click="activeTab = 'contracts'">
        Contratos
      </button>
      <button class="z-tab" :class="{ 'z-tab--active': activeTab === 'profitability' }" @click="activeTab = 'profitability'">
        Lucratividade
      </button>
    </div>

    <!-- Invoices tab -->
    <div v-if="activeTab === 'invoices'" class="z-table-wrap">
      <table class="z-table">
        <thead>
          <tr>
            <th>Cliente</th>
            <th>Tipo</th>
            <th>Valor</th>
            <th>Vencimento</th>
            <th>Status</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="inv in invoices" :key="inv.id">
            <td style="font-weight: var(--z-font-medium);">{{ inv.client }}</td>
            <td style="color: var(--z-text-muted);">{{ inv.type }}</td>
            <td style="font-family: var(--z-font-mono); font-size: var(--z-text-sm);">
              {{ formatCurrency(inv.amount) }}
            </td>
            <td style="color: var(--z-text-secondary); font-size: var(--z-text-sm);">
              {{ new Date(inv.due).toLocaleDateString('pt-BR') }}
            </td>
            <td>
              <span
                class="z-badge"
                :class="`z-badge--${statusVariant[inv.status]} z-badge--sm`"
                style="display: inline-flex;"
              >
                <span class="z-badge__dot" />
                {{ statusLabel[inv.status] }}
              </span>
            </td>
            <td>
              <div style="display: flex; gap: var(--z-space-2); justify-content: flex-end;">
                <button v-if="inv.status === 'pending' || inv.status === 'overdue'" class="z-btn z-btn--success z-btn--sm">
                  Marcar Pago
                </button>
                <button class="z-btn z-btn--ghost z-btn--sm">Ver</button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Contracts / Profitability placeholder -->
    <div v-else class="empty-state">
      <div class="empty-state-icon">◎</div>
      <p class="empty-state-title">Em breve</p>
      <p class="empty-state-desc">Esta seção está em desenvolvimento.</p>
    </div>
  </div>
</template>
