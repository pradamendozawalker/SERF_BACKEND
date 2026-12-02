
from sqlalchemy import Column, Integer, String, Numeric, Date, Boolean
from app.database import Base


class Producto(Base):

    __tablename__ = "productos"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    codigo = Column(
        String(50),
        unique=True,
        nullable=False
    )

    nombre = Column(
        String(150),
        nullable=False
    )

    descripcion = Column(
        String(500),
        nullable=True
    )

    categoria = Column(
        String(100),
        nullable=False
    )

    costo_importacion = Column(
        Numeric(12, 2),
        nullable=False
    )

    # Moneda en la que se compró o importó el producto.
    # Ejemplo: CNY (yuan chino).
    moneda_origen = Column(
        String(3),
        nullable=False,
        default="CNY"
    )

    precio_venta_sugerido = Column(
        Numeric(12, 2),
        nullable=False
    )

    # Moneda de venta de la sucursal.
    # Ejemplo: PEN (sol peruano).
    moneda_local = Column(
        String(3),
        nullable=False,
        default="PEN"
    )

    proveedor = Column(
        String(150),
        nullable=False
    )

    fecha_importacion = Column(
        Date,
        nullable=False
    )

    stock_inicial = Column(
        Integer,
        nullable=False
    )

    cantidad_stock = Column(
        Integer,
        nullable=False
    )

    activo = Column(
        Boolean,
        nullable=False,
        default=True
    )
