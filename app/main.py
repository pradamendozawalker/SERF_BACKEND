
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine

# Importar modelos para que SQLAlchemy registre las tablas
from app import usuario
from app.models.producto import Producto
from app.inventario.movimiento import MovimientoInventario
from app.ventas.models import Venta, DetalleVenta

# Importar routers
from app.routers.productos import router as productos_router
from app.inventario.router import router as inventario_router
from app.ventas.router import router as ventas_router
from app.auth.router import router as auth_router
from app.reportes.router import router as reportes_router


# Crear las tablas durante el inicio de FastAPI
@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


# Crear la aplicación
app = FastAPI(
    title="SERF Backend",
    description="Sistema Empresarial de Gestión de Reportes Financieros",
    version="1.0.0",
    lifespan=lifespan
)


# Permitir la conexión desde Angular
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200",
        "http://127.0.0.1:4200",
        "https://serf-fronted.vercel.app",
        "https://serf-sistema.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Registrar routers
app.include_router(productos_router)
app.include_router(auth_router)
app.include_router(reportes_router)
app.include_router(inventario_router)
app.include_router(ventas_router)


# Ruta principal
@app.get("/")
def inicio():
    return {
        "mensaje": "Bienvenido al Backend SERF",
        "estado": "Servidor funcionando"
    }


# Ruta para comprobar el estado
@app.get("/health")
def verificar_estado():
    return {
        "sistema": "SERF",
        "estado": "Activo"
    }
