from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.inventario.schemas import MovimientoCrear
from app.inventario.service import (
    registrar_movimiento,
    listar_movimientos
)

router = APIRouter(
    prefix="/api/inventario",
    tags=["Inventario"]
)


def obtener_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/movimientos", status_code=201)
def crear_movimiento(
    datos: MovimientoCrear,
    db: Session = Depends(obtener_db)
):
    try:
        movimiento = registrar_movimiento(db, datos)

    except ValueError as e:
        raise HTTPException(
            status_code=409,
            detail=str(e)
        )

    return {
        "mensaje": "Movimiento registrado correctamente",
        "id": movimiento.id,
        "producto_id": movimiento.producto_id,
        "tipo": movimiento.tipo,
        "cantidad": movimiento.cantidad,
        "motivo": movimiento.motivo,
        "fecha": movimiento.fecha
    }

@router.get("/movimientos")
def obtener_movimientos(db: Session = Depends(obtener_db)):
    movimientos = listar_movimientos(db)

    return movimientos