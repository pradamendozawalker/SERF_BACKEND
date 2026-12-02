
from decimal import Decimal

from sqlalchemy.orm import Session, selectinload

from app.models.producto import Producto
from app.inventario.movimiento import MovimientoInventario
from app.ventas.models import Venta, DetalleVenta
from app.ventas.schemas import VentaCrear
from app.configuracion.configuracion_global import ConfiguracionGlobal


def registrar_venta(db: Session, datos: VentaCrear):
    try:
        # Verificar que el número de factura no exista
        factura_existente = (
            db.query(Venta)
            .filter(Venta.numero_factura == datos.numero_factura)
            .first()
        )

        if factura_existente:
            raise ValueError("El número de factura ya existe")

        total = Decimal("0.00")
        detalles_venta = []

        # Obtener la configuración corporativa
        configuracion = ConfiguracionGlobal()

        # Moneda utilizada por la sucursal
        moneda_local = datos.moneda_local.upper()

        # Validar productos y calcular el total
        for detalle in datos.detalles:
            producto = (
                db.query(Producto)
                .filter(Producto.id == detalle.producto_id)
                .first()
            )

            if not producto:
                raise ValueError(
                    f"El producto {detalle.producto_id} no existe"
                )

            if not producto.activo:
                raise ValueError(
                    f"El producto {producto.nombre} está desactivado"
                )

            # Validar que el producto pertenezca a la moneda de la sucursal
            if producto.moneda_local.upper() != moneda_local:
                raise ValueError(
                    f"El producto {producto.nombre} tiene moneda "
                    f"{producto.moneda_local}, pero la venta está "
                    f"registrada en moneda {moneda_local}"
                )

            if producto.cantidad_stock < detalle.cantidad:
                raise ValueError(
                    f"Stock insuficiente para {producto.nombre}"
                )

            precio = Decimal(str(producto.precio_venta_sugerido))
            subtotal = precio * detalle.cantidad
            total += subtotal

            detalles_venta.append({
                "producto": producto,
                "cantidad": detalle.cantidad,
                "precio": precio,
                "subtotal": subtotal
            })

        # Convertir el total a la moneda corporativa
        total_corporativo = (
            configuracion.convertir_a_corporativa(
                total,
                moneda_local
            )
        )

        # Crear la venta
        nueva_venta = Venta(
            numero_factura=datos.numero_factura,
            cliente=datos.cliente,
            metodo_pago=datos.metodo_pago,
            total=total,
            moneda_local=moneda_local,
            total_corporativo=total_corporativo,
            moneda_corporativa=configuracion.moneda_corporativa
        )

        db.add(nueva_venta)
        db.flush()

        # Crear detalles y movimientos de inventario
        for detalle in detalles_venta:
            producto = detalle["producto"]
            cantidad = detalle["cantidad"]

            nuevo_detalle = DetalleVenta(
                venta_id=nueva_venta.id,
                producto_id=producto.id,
                cantidad=cantidad,
                precio_unitario=detalle["precio"],
                subtotal=detalle["subtotal"]
            )

            # Descontar stock
            producto.cantidad_stock -= cantidad

            # Registrar movimiento de salida
            movimiento = MovimientoInventario(
                producto_id=producto.id,
                tipo="SALIDA",
                cantidad=cantidad,
                motivo=f"Venta {datos.numero_factura}"
            )

            db.add(nuevo_detalle)
            db.add(movimiento)

        db.commit()
        db.refresh(nueva_venta)

        return nueva_venta

    except Exception:
        db.rollback()
        raise


def listar_ventas(db: Session):
    ventas = (
        db.query(Venta)
        .options(selectinload(Venta.detalles))
        .order_by(Venta.id.desc())
        .all()
    )

    return ventas


def obtener_venta_por_id(db: Session, venta_id: int):
    venta = (
        db.query(Venta)
        .options(selectinload(Venta.detalles))
        .filter(Venta.id == venta_id)
        .first()
    )

    if venta is None:
        raise ValueError("La venta no existe.")

    return venta


def anular_venta(db: Session, venta_id: int):
    venta = (
        db.query(Venta)
        .options(selectinload(Venta.detalles))
        .filter(Venta.id == venta_id)
        .first()
    )

    if venta is None:
        raise ValueError("La venta no existe.")

    if venta.anulada:
        raise ValueError("La venta ya se encuentra anulada.")

    try:
        # Devolver los productos al inventario
        for detalle in venta.detalles:
            producto = (
                db.query(Producto)
                .filter(Producto.id == detalle.producto_id)
                .first()
            )

            if producto is None:
                raise ValueError(
                    f"No se encuentra el producto ID "
                    f"{detalle.producto_id}."
                )

            producto.cantidad_stock += detalle.cantidad

            # Registrar movimiento de entrada
            movimiento = MovimientoInventario(
                producto_id=producto.id,
                tipo="ENTRADA",
                cantidad=detalle.cantidad,
                motivo=f"Anulación de venta {venta.numero_factura}"
            )

            db.add(movimiento)

        venta.anulada = True

        db.commit()
        db.refresh(venta)

        return venta

    except Exception:
        db.rollback()
        raise
