
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.ventas.models import Venta, DetalleVenta


def obtener_datos_reporte(
    db: Session,
    fecha_inicio: datetime,
    fecha_fin: datetime
) -> dict:
    """
    Obtiene los datos financieros de las ventas
    no anuladas dentro del periodo indicado.
    """

    consulta_ventas = db.query(
        func.count(Venta.id),
        func.coalesce(func.sum(Venta.total), 0),
        func.coalesce(func.sum(Venta.total_corporativo), 0)
    ).filter(
        Venta.anulada == False,
        Venta.fecha >= fecha_inicio,
        Venta.fecha < fecha_fin
    )

    cantidad_ventas, ingresos_locales, ingresos_corporativos = (
        consulta_ventas.one()
    )

    cantidad_productos = db.query(
        func.coalesce(func.sum(DetalleVenta.cantidad), 0)
    ).join(
        Venta,
        DetalleVenta.venta_id == Venta.id
    ).filter(
        Venta.anulada == False,
        Venta.fecha >= fecha_inicio,
        Venta.fecha < fecha_fin
    ).scalar()

    return {
        "resumen": {
            "cantidad_ventas": cantidad_ventas,
            "ingresos_locales": float(ingresos_locales),
            "ingresos_corporativos": float(ingresos_corporativos)
        },
        "Ingresos por ventas": {
            "total_local": float(ingresos_locales),
            "total_corporativo": float(ingresos_corporativos)
        },
        "Productos vendidos": {
            "cantidad": int(cantidad_productos)
        },
        "Conclusiones": {
            "resultado": (
                "Periodo con ingresos positivos"
                if ingresos_corporativos > 0
                else "Periodo sin ingresos registrados"
            )
        },
        "conclusiones": [
            f"Se registraron {cantidad_ventas} ventas no anuladas.",
            f"Se vendieron {cantidad_productos} unidades de productos."
        ]
    }
