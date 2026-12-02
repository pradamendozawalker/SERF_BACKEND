
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker, declarative_base

# Datos de conexión
USUARIO = "root"
PASSWORD = "W@lker44892127!"
HOST = "localhost"
PUERTO = 3306
BASE_DATOS = "serf_db"

# Construir la dirección de conexión
DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=USUARIO,
    password=PASSWORD,
    host=HOST,
    port=PUERTO,
    database=BASE_DATOS
)

# Crear el motor de conexión
engine = create_engine(
    DATABASE_URL,
    echo=True
)

# Crear sesiones
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base para los modelos
Base = declarative_base()

if __name__ == "__main__":
    try:
        with engine.connect() as conexion:
            print("CONEXIÓN EXITOSA CON MYSQL")
    except Exception as error:
        print("ERROR DE CONEXIÓN:")
        print(error)