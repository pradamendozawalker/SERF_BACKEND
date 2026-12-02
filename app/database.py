
import os

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

load_dotenv()

# Configuración obtenida desde las variables de entorno
USUARIO = os.getenv("DB_USER")
PASSWORD = os.getenv("DB_PASSWORD")
HOST = os.getenv("DB_HOST")
PUERTO = int(os.getenv("DB_PORT", "4000"))
BASE_DATOS = os.getenv("DB_NAME", "serf_db")

# Verificar que las variables necesarias existan
if not all([USUARIO, PASSWORD, HOST, BASE_DATOS]):
    raise RuntimeError(
        "Faltan variables de entorno para conectar con MySQL."
    )

# Crear URL de conexión de forma segura
DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=USUARIO,
    password=PASSWORD,
    host=HOST,
    port=PUERTO,
    database=BASE_DATOS,
)

# Motor SQLAlchemy
engine = create_engine(
    DATABASE_URL,
    echo=False,
    pool_pre_ping=True,
    pool_recycle=3600,
)

# Sesiones de base de datos
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

# Base para los modelos
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
