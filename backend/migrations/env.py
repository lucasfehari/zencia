"""Alembic Environment Configuration."""

from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context
import sys
import os

# Adicionar o diretório backend ao path para importar os models
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Importar todos os models para garantir que sejam detectados pelo Alembic
from app.core.database import Base
from app.core.config import settings

# Importar todos os models (ordem importa — foreign keys)
import app.agencies.models    # noqa: F401
import app.clients.models     # noqa: F401
import app.financial.models   # noqa: F401
import app.projects.models    # noqa: F401
import app.workflows.models   # noqa: F401
import app.tasks.models       # noqa: F401
import app.approvals.models   # noqa: F401
import app.notifications.models  # noqa: F401

# this is the Alembic Config object
config = context.config

# Override sqlalchemy.url com a URL do settings (suporte a .env)
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL_SYNC)

# Interpret the config file for Python logging
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Target metadata para autogenerate
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
        compare_server_default=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
            compare_server_default=True,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
