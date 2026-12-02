
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.auth.dependencies import obtener_usuario_actual

from app.ventas.schemas import VentaCrear, VentaRespuesta
from app.ventas.service import (
    registrar_venta,
    listar_ventas,
    obtener_venta_por_id,
    anular_venta
)


router = APIRouter(
    prefix="/api/ventas",
    tags=["Ventas"],
    dependencies=[Depends(obtener_usuario_actual)]
)


def obtener_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post("/", status_code=201)
def crear_venta(
    datos: VentaCrear,
    db: Session = Depends(obtener_db)
):
    try:
        venta = registrar_venta(db, datos)

    except ValueError as e:
        raise HTTPException(
            status_code=409,
            detail=str(e)
        )

    return {
        "mensaje": "Venta registrada correctamente",
        "id": venta.id,
        "numero_factura": venta.numero_factura,
        "cliente": venta.cliente,
        "metodo_pago": venta.metodo_pago,
        "total": venta.total,
        "moneda_local": venta.moneda_local,
        "total_corporativo": venta.total_corporativo,
        "moneda_corporativa": venta.moneda_corporativa,
        "fecha": venta.fecha
    }


@router.get("/", response_model=list[VentaRespuesta])
def obtener_ventas(
    db: Session = Depends(obtener_db)
):
    ventas = listar_ventas(db)
    return ventas


@router.get("/{venta_id}", response_model=VentaRespuesta)
def obtener_venta(
    venta_id: int,
    db: Session = Depends(obtener_db)
):
    try:
        venta = obtener_venta_por_id(db, venta_id)

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )

    return venta


@router.post("/{venta_id}/anular")
def endpoint_anular_venta(
    venta_id: int,
    db: Session = Depends(obtener_db)
):
    try:
        venta = anular_venta(db, venta_id)

    except ValueError as e:
        raise HTTPException(
            status_code=409,
            detail=str(e)
        )

    return {
        "mensaje": "Venta anulada correctamente",
        "id": venta.id,
        "numero_factura": venta.numero_factura,
        "anulada": venta.anulada
    }
