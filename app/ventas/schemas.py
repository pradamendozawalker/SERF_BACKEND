
from decimal import Decimal
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field, ConfigDict


class DetalleVentaCrear(BaseModel):
    producto_id: int = Field(gt=0)
    cantidad: int = Field(gt=0)


class VentaCrear(BaseModel):
    numero_factura: str = Field(min_length=3, max_length=30)
    cliente: str = Field(min_length=2, max_length=150)

    metodo_pago: Literal[
        "EFECTIVO",
        "TARJETA",
        "TRANSFERENCIA"
    ]

    # Moneda utilizada por la sucursal donde se realiza la venta
    moneda_local: str = Field(
        default="PEN",
        pattern=r"^[A-Z]{3}$"
    )

    detalles: list[DetalleVentaCrear] = Field(min_length=1)


class DetalleVentaRespuesta(BaseModel):
    id: int
    producto_id: int
    cantidad: int
    precio_unitario: Decimal
    subtotal: Decimal

    model_config = ConfigDict(from_attributes=True)


class VentaRespuesta(BaseModel):
    id: int
    numero_factura: str
    cliente: str
    metodo_pago: str
    fecha: datetime

    # Total en moneda de la sucursal
    total: Decimal
    moneda_local: str

    # Total convertido a moneda corporativa
    total_corporativo: Decimal
    moneda_corporativa: str

    anulada: bool

    detalles: list[DetalleVentaRespuesta]

    model_config = ConfigDict(from_attributes=True)
