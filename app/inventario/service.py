
from sqlalchemy.orm import Session

from app.models.producto import Producto
from app.inventario.movimiento import MovimientoInventario
from app.inventario.schemas import MovimientoCrear


def registrar_movimiento(db: Session,datos: MovimientoCrear):
    # Buscar el producto
    producto = (
        db.query(Producto)
        .filter(Producto.id == datos.producto_id)
        .first()
    )

    if not producto:
        raise ValueError("El producto no existe")

    # Comprobar que esté activo
    if not producto.activo:
        raise ValueError("El producto está desactivado")

    # Procesar entrada o salida
    if datos.tipo == "ENTRADA":
        producto.cantidad_stock += datos.cantidad

    elif datos.tipo == "SALIDA":
        if producto.cantidad_stock < datos.cantidad:
            raise ValueError("Stock insuficiente")

        producto.cantidad_stock -= datos.cantidad

    # Crear el registro del movimiento
    nuevo_movimiento = MovimientoInventario(
        producto_id=datos.producto_id,
        tipo=datos.tipo,
        cantidad=datos.cantidad,
        motivo=datos.motivo
    )

    try:
        db.add(nuevo_movimiento)
        db.commit()
        db.refresh(nuevo_movimiento)

    except Exception:
        db.rollback()
        raise

    return nuevo_movimiento

def listar_movimientos(db: Session):
    movimientos = (
        db.query(MovimientoInventario)
        .order_by(MovimientoInventario.id.desc())
        .all()
    )

    return movimientos