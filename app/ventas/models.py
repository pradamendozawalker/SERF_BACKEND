
from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Numeric,
    ForeignKey
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from sqlalchemy import Boolean, text

from app.database import Base


class Venta(Base):
    __tablename__ = "ventas"

    id = Column(Integer, primary_key=True, autoincrement=True)
    numero_factura = Column(String(30), unique=True, nullable=False)
    cliente = Column(String(150), nullable=False)
    metodo_pago = Column(String(30), nullable=False)
    fecha = Column(DateTime, nullable=False, server_default=func.now())
    total = Column(Numeric(12, 2), nullable=False, default=0)

        # Moneda de la sucursal donde se realizó la venta
    moneda_local = Column(
        String(3),
        nullable=False,
        default="PEN"
    )

    # Importe convertido a la moneda corporativa
    total_corporativo = Column(
        Numeric(12, 2),
        nullable=False,
        default=0
    )

    moneda_corporativa = Column(
        String(3),
        nullable=False,
        default="EUR"
    )
    
    detalles = relationship(
        "DetalleVenta",
        back_populates="venta",
        cascade="all, delete-orphan"
    )

    anulada = Column(
    Boolean,
    nullable=False,
    default=False,
    server_default=text("0")
    )

class DetalleVenta(Base):
    __tablename__ = "detalles_venta"

    id = Column(Integer, primary_key=True, autoincrement=True)

    venta_id = Column(
        Integer,
        ForeignKey("ventas.id"),
        nullable=False
    )

    producto_id = Column(
        Integer,
        ForeignKey("productos.id"),
        nullable=False
    )

    cantidad = Column(Integer, nullable=False)
    precio_unitario = Column(Numeric(12, 2), nullable=False)
    subtotal = Column(Numeric(12, 2), nullable=False)

    venta = relationship(
        "Venta",
        back_populates="detalles"
    )
