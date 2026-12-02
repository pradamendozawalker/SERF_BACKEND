
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func

from app.database import Base


class MovimientoInventario(Base):

    __tablename__ = "movimientos_inventario"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    producto_id = Column(
        Integer,
        ForeignKey("productos.id"),
        nullable=False
    )

    tipo = Column(
        String(20),
        nullable=False
    )

    cantidad = Column(
        Integer,
        nullable=False
    )

    motivo = Column(
        String(250),
        nullable=False
    )

    fecha = Column(
        DateTime,
        nullable=False,
        server_default=func.now()
    )
