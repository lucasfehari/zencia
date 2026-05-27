"""Script de seed para dados de desenvolvimento.

Cria:
- 1 Agência demo
- 1 Usuário admin
- 1 Cliente de teste
- 1 Workflow template padrão com 5 steps
- 1 Projeto de exemplo
"""

import asyncio
import uuid
from datetime import date, datetime, timezone

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

# Importar settings e models
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.config import settings
from app.core.security import get_password_hash
from app.agencies.models import Agency, User, UserRole, UserStatus
from app.clients.models import Client, ClientStatus
from app.workflows.models import Workflow, WorkflowStep
from app.projects.models import Project, ProjectStatus
from app.financial.models import Contract, ContractType, ContractStatus

AGENCY_ID = uuid.UUID("00000000-0000-0000-0000-000000000001")
ADMIN_ID  = uuid.UUID("00000000-0000-0000-0000-000000000002")
CLIENT_ID = uuid.UUID("00000000-0000-0000-0000-000000000003")
WORKFLOW_ID = uuid.UUID("00000000-0000-0000-0000-000000000004")


async def seed():
    engine = create_async_engine(settings.DATABASE_URL, echo=False)
    SessionFactory = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

    async with SessionFactory() as db:
        # Agência
        agency = Agency(
            id=AGENCY_ID,
            name="Agência Demo",
            contact_email="admin@demo.com",
            plan="trial",
        )
        db.add(agency)

        # Usuário admin
        user = User(
            id=ADMIN_ID,
            agency_id=AGENCY_ID,
            name="Lucas Admin",
            email="admin@demo.com",
            password_hash=get_password_hash("password123"),
            role=UserRole.AGENCY_ADMIN,
            status=UserStatus.ACTIVE,
        )
        db.add(user)

        # Cliente
        client = Client(
            id=CLIENT_ID,
            agency_id=AGENCY_ID,
            name="Nike Brasil",
            contact_person="João Silva",
            contact_email="joao@nike.com",
            status=ClientStatus.ACTIVE,
        )
        db.add(client)

        # Workflow template padrão
        workflow = Workflow(
            id=WORKFLOW_ID,
            agency_id=AGENCY_ID,
            name="Produção de Conteúdo",
            description="Workflow padrão para produção de posts, artes e vídeos",
            is_template=True,
        )
        db.add(workflow)

        steps_data = [
            {"name": "Briefing", "color": "#3B82F6", "requires_client_approval": False},
            {"name": "Criação", "color": "#8B5CF6", "requires_client_approval": False},
            {"name": "Revisão Interna", "color": "#F59E0B", "requires_client_approval": False},
            {"name": "Aprovação Cliente", "color": "#EC4899", "requires_client_approval": True},
            {"name": "Publicado", "color": "#10B981", "requires_client_approval": False},
        ]

        for i, step_data in enumerate(steps_data):
            step = WorkflowStep(
                workflow_id=WORKFLOW_ID,
                name=step_data["name"],
                order_index=i,
                color=step_data["color"],
                requires_client_approval=step_data["requires_client_approval"],
            )
            db.add(step)

        # Contrato
        contract = Contract(
            agency_id=AGENCY_ID,
            client_id=CLIENT_ID,
            type=ContractType.FEE,
            value=15000,
            currency="BRL",
            start_date=date(2025, 1, 1),
            recurrence_interval="monthly",
            status=ContractStatus.ACTIVE,
            description="Fee mensal - gestão de redes sociais e produção de conteúdo",
        )
        db.add(contract)

        await db.commit()
        print("✅ Seed executado com sucesso!")
        print(f"   Agency: {agency.name} ({AGENCY_ID})")
        print(f"   Admin:  {user.email} / password123")
        print(f"   Client: {client.name} ({CLIENT_ID})")
        print(f"   Workflow: {workflow.name} com {len(steps_data)} steps")

    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(seed())
