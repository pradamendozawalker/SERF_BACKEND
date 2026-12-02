
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.schemas.producto import ProductoCrear, ProductoRespuesta
from app.service.productos import registrar_producto
from app.service.productos import listar_productos
from fastapi import Query
from app.service.productos import buscar_productos
from app.service.productos import actualizar_producto
from app.schemas.producto import (
    ProductoCrear,
    ProductoRespuesta,
    ProductoActualizar
)

from app.service.productos import desactivar_producto

router = APIRouter(
    prefix="/api/productos",
    tags=["Productos"]
)


# Obtener una sesión de base de datos
def obtener_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


# Registrar un producto
@router.post(
    "/",
    response_model=ProductoRespuesta,
    status_code=201
)
def crear_producto(
    datos: ProductoCrear,
    db: Session = Depends(obtener_db)
):
    try:
        producto = registrar_producto(db, datos)
        return producto

    except ValueError as error:
        raise HTTPException(
            status_code=409,
            detail=str(error)
        )


@router.get(
    "/",
    response_model=list[ProductoRespuesta]
)
def obtener_productos(
    db: Session = Depends(obtener_db)
):
    return listar_productos(db)


@router.get(
    "/buscar",
    response_model=list[ProductoRespuesta]
)
def buscar_productos_api(
    termino: str = Query(min_length=1),
    db: Session = Depends(obtener_db)
):
    return buscar_productos(db, termino)


@router.patch(
    "/{producto_id}",
    response_model=ProductoRespuesta
)
def modificar_producto(
    producto_id: int,
    datos: ProductoActualizar,
    db: Session = Depends(obtener_db)
):
    try:
        producto = actualizar_producto(
            db,
            producto_id,
            datos
        )

        if producto is None:
            raise HTTPException(
                status_code=404,
                detail="Producto no encontrado"
            )

        return producto

    except ValueError as error:
        raise HTTPException(
            status_code=409,
            detail=str(error)
        )

@router.delete("/{producto_id}")
def eliminar_producto(
    producto_id: int,
    db: Session = Depends(obtener_db)
):
    producto = desactivar_producto(db, producto_id)

    if producto is None:
        raise HTTPException(
            status_code=404,
            detail="Producto no encontrado"
        )

    return {
        "mensaje": "Producto desactivado correctamente",
        "id": producto.id,
        "codigo": producto.codigo,
        "activo": producto.activo
    }