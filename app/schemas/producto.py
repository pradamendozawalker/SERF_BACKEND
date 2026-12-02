
from pydantic import BaseModel, Field
from datetime import date
from decimal import Decimal


class ProductoCrear(BaseModel):

    codigo: str = Field(min_length=1, max_length=50)

    nombre: str = Field(min_length=1, max_length=150)

    descripcion: str | None = None

    categoria: str = Field(min_length=1, max_length=100)

    costo_importacion: Decimal = Field(ge=0)

    moneda_origen: str = Field(
        default="CNY",
        min_length=3,
        max_length=3,
        pattern="^[A-Z]{3}$"
    )

    precio_venta_sugerido: Decimal = Field(ge=0)

    moneda_local: str = Field(
        default="PEN",
        min_length=3,
        max_length=3,
        pattern="^[A-Z]{3}$"
    )

    proveedor: str = Field(min_length=1, max_length=150)

    fecha_importacion: date

    stock_inicial: int = Field(ge=0)


class ProductoRespuesta(BaseModel):

    id: int
    codigo: str
    nombre: str
    descripcion: str | None
    categoria: str

    costo_importacion: Decimal
    moneda_origen: str

    precio_venta_sugerido: Decimal
    moneda_local: str

    proveedor: str
    fecha_importacion: date

    stock_inicial: int
    cantidad_stock: int
    activo: bool

    class Config:
        from_attributes = True


class ProductoActualizar(BaseModel):

    codigo: str | None = None
    nombre: str | None = None
    descripcion: str | None = None
    categoria: str | None = None

    costo_importacion: Decimal | None = Field(
        default=None,
        ge=0
    )

    moneda_origen: str | None = Field(
        default=None,
        min_length=3,
        max_length=3,
        pattern="^[A-Z]{3}$"
    )

    precio_venta_sugerido: Decimal | None = Field(
        default=None,
        ge=0
    )

    moneda_local: str | None = Field(
        default=None,
        min_length=3,
        max_length=3,
        pattern="^[A-Z]{3}$"
    )

    proveedor: str | None = None
    fecha_importacion: date | None = None

    cantidad_stock: int | None = Field(
        default=None,
        ge=0
    )

