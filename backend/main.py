from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.core.config import settings
from app.auth.router import router as auth_router
from app.agencies.router import router as agencies_router
from app.financial.router import router as financial_router
from app.clients.router import router as clients_router
from app.projects.router import router as projects_router
from app.workflows.router import router as workflows_router
from app.tasks.router import router as tasks_router
from app.approvals.router import router as approvals_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print(f"🚀 Zencia API starting in {settings.APP_ENV} mode")
    yield
    # Shutdown
    print("👋 Zencia API shutting down")


app = FastAPI(
    title="Zencia API",
    description="SaaS All-in-One para Agências de Marketing",
    version="0.1.0",
    lifespan=lifespan,
    docs_url="/docs" if settings.APP_DEBUG else None,
    redoc_url="/redoc" if settings.APP_DEBUG else None,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(auth_router, prefix="/api/v1")
app.include_router(agencies_router, prefix="/api/v1")
app.include_router(financial_router, prefix="/api/v1")
app.include_router(clients_router, prefix="/api/v1")
app.include_router(projects_router, prefix="/api/v1")
app.include_router(workflows_router, prefix="/api/v1")
app.include_router(tasks_router, prefix="/api/v1")
app.include_router(approvals_router, prefix="/api/v1")


@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "0.1.0"}
