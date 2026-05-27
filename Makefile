.PHONY: help up down logs build shell-backend shell-web db-upgrade db-seed clean

# Ajuda por padrão
help:
	@echo "Zencia SaaS — Comandos Make"
	@echo "--------------------------------------------------------"
	@echo "  make up           : Inicia todos os containers em background"
	@echo "  make down         : Para e remove os containers"
	@echo "  make build        : Faz o rebuild das imagens Docker"
	@echo "  make logs         : Exibe os logs de todos os containers"
	@echo "  make db-upgrade   : Roda as migrações no banco de dados (Alembic)"
	@echo "  make db-seed      : Popula o banco com dados de teste"
	@echo "  make clean        : Remove containers e APAGA OS DADOS (CUIDADO)"
	@echo "--------------------------------------------------------"

up:
	cd deploy/docker && docker compose up -d

down:
	cd deploy/docker && docker compose down

build:
	cd deploy/docker && docker compose build

logs:
	cd deploy/docker && docker compose logs -f

db-upgrade:
	cd deploy/docker && docker compose exec backend alembic upgrade head

db-seed:
	cd deploy/docker && docker compose exec backend python database/seeds/seed.py

clean:
	@echo "Atenção: Isso apagará o banco de dados!"
	cd deploy/docker && docker compose down -v
