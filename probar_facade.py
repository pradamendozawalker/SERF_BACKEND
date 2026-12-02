
from app.reportes.facade import ReporteFinancieroFacade


facade = ReporteFinancieroFacade()

datos = {
    "resumen": {
        "ingresos": 15000,
        "cantidad_ventas": 120
    },
    "Ingresos por ventas": {
        "total": 15000
    },
    "Productos vendidos": {
        "cantidad": 120
    },
    "Conclusiones": {
        "resultado": "Periodo con ingresos positivos"
    },
    "conclusiones": [
        "Los ingresos del periodo fueron positivos."
    ],
    "responsable": "Administrador"
}

reporte = facade.generar_reporte(
    tipo="MENSUAL",
    periodo="Noviembre 2026",
    datos=datos
)

print(reporte)
