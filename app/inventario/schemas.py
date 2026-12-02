
from pydantic import BaseModel, Field
from typing import Literal


class MovimientoCrear(BaseModel):

    producto_id: int = Field(gt=0)

    tipo: Literal["ENTRADA", "SALIDA"]

    cantidad: int = Field(gt=0)

    motivo: str = Field(min_length=3, max_length=250)
