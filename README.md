# Zencia — SaaS All-in-One para Agências de Marketing

> Plataforma que centraliza toda a operação de agências de marketing: workflows, gestão operacional, financeiro e portal do cliente.

## Stack

| Camada | Tecnologia |
|--------|-----------|
| Frontend (Web + Portal) | Nuxt 3 (Vue 3) + CSS Puro |
| Backend | FastAPI (Python 3.12+) |
| Banco de Dados | PostgreSQL 16 + Redis 7 |
| Monorepo | pnpm workspaces + Turborepo |
| Deploy | Docker Compose + Nginx |

## Estrutura do Projeto

```
/zencia
├── /apps
│   ├── /web              # App principal da agência (Nuxt 3)
│   └── /client-portal    # Portal do cliente (Nuxt 3)
├── /packages
│   ├── /ui               # Design system compartilhado
│   ├── /api-client       # Cliente HTTP tipado
│   └── /shared-types     # TypeScript types
├── /layers
│   └── /auth             # Nuxt Layer de autenticação
├── /backend              # FastAPI backend
├── /deploy               # Docker, Nginx, CI/CD
├── /database             # Seeds de desenvolvimento
└── /docs                 # Documentação técnica
```

## Setup Rápido

### Pré-requisitos
- Node.js >= 20.x
- pnpm >= 9.x
- Python >= 3.12
- Docker & Docker Compose

### 1. Clone e instale dependências
```bash
git clone <repo>
cd zencia
pnpm install
```

### 2. Configure variáveis de ambiente
```bash
cp .env.example .env
# Edite o .env com suas configurações
```

### 3. Inicie os serviços com Docker
```bash
docker compose -f deploy/docker/docker-compose.yml up -d
```

### 4. Execute as migrações do banco
```bash
cd backend
python -m alembic upgrade head
python -m app.core.seed  # Dados de desenvolvimento
```

### 5. Inicie o desenvolvimento
```bash
pnpm dev
```

- **Web app (agência):** http://localhost:3000
- **Portal do cliente:** http://localhost:3001
- **API (FastAPI):** http://localhost:8000
- **API Docs:** http://localhost:8000/docs

## Módulos

| Módulo | Descrição |
|--------|-----------|
| Auth | JWT, roles (agency_admin, agency_member, client) |
| Agencies | Multi-tenancy, convites, configurações |
| Clients | CRM básico de clientes |
| Projects | Projetos vinculados a contratos |
| Workflows | Motor de rotas de produção customizáveis |
| Tasks | Kanban, timesheets, anexos, checklists |
| Financial | Contratos, faturas, rentabilidade por cliente |
| Approvals | Portal de aprovação para clientes |
| Notifications | Sistema de alertas internos e externos |

## Licença

Propriedade privada — Zencia © 2025
