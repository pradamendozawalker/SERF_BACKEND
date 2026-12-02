
from copy import deepcopy


class PlantillaReporte:
    """
    Plantilla base para reportes financieros.
    Implementa el patrón Prototype mediante clonación.
    """

    def __init__(
        self,
        nombre: str,
        tipo: str,
        secciones: list[str]
    ):
        self.nombre = nombre
        self.tipo = tipo
        self.secciones = secciones

    def clonar(self):
        """
        Crea una copia independiente de la plantilla.
        """
        return deepcopy(self)

    def mostrar_plantilla(self):
        return {
            "nombre": self.nombre,
            "tipo": self.tipo,
            "secciones": self.secciones
        }


# Plantilla para reporte mensual
plantilla_mensual = PlantillaReporte(
    nombre="Reporte Financiero Mensual",
    tipo="MENSUAL",
    secciones=[
        "Resumen financiero",
        "Ingresos por ventas",
        "Productos vendidos",
        "Conclusiones"
    ]
)


# Plantilla para reporte trimestral
plantilla_trimestral = PlantillaReporte(
    nombre="Reporte Financiero Trimestral",
    tipo="TRIMESTRAL",
    secciones=[
        "Resumen financiero",
        "Ingresos trimestrales",
        "Comparación mensual",
        "Conclusiones"
    ]
)


# Plantilla para reporte anual
plantilla_anual = PlantillaReporte(
    nombre="Reporte Financiero Anual",
    tipo="ANUAL",
    secciones=[
        "Resumen financiero",
        "Ingresos anuales",
        "Comparación trimestral",
        "Conclusiones"
    ]
)
