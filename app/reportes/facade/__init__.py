
from datetime import datetime

from app.reportes.prototype import (
    plantilla_mensual,
    plantilla_trimestral,
    plantilla_anual
)

from app.reportes.builder import ReporteFinancieroBuilder

from app.reportes.composite import (
    SeccionReporte,
    ReporteCompuesto
)

from app.reportes.decorator import (
    ReporteBase,
    DecoradorMarcaAgua,
    DecoradorFirma
)

from app.reportes.service import obtener_datos_reporte


class ReporteFinancieroFacade:
    """
    Facade:
    coordina los patrones de diseño para generar
    un reporte financiero completo.
    """

    def generar_reporte(
        self,
        tipo: str,
        periodo: str,
        datos: dict
    ) -> dict:

        tipo = tipo.upper()

        plantillas = {
            "MENSUAL": plantilla_mensual,
            "TRIMESTRAL": plantilla_trimestral,
            "ANUAL": plantilla_anual
        }

        if tipo not in plantillas:
            raise ValueError(
                "Tipo de reporte no válido. "
                "Use MENSUAL, TRIMESTRAL o ANUAL."
            )

        plantilla = plantillas[tipo].clonar()

        # Builder
        builder = ReporteFinancieroBuilder()
        builder.establecer_titulo(plantilla.nombre)
        builder.establecer_periodo(periodo)
        builder.agregar_resumen(datos.get("resumen", {}))

        # Composite
        reporte_compuesto = ReporteCompuesto(
            "Secciones del reporte"
        )

        for nombre_seccion in plantilla.secciones:
            contenido = datos.get(nombre_seccion, {})

            seccion = SeccionReporte(
                nombre_seccion,
                contenido
            )

            reporte_compuesto.agregar(seccion)

            builder.agregar_seccion(
                nombre_seccion,
                contenido
            )

        for conclusion in datos.get("conclusiones", []):
            builder.agregar_conclusion(conclusion)

        reporte = builder.obtener_reporte()
        reporte["estructura"] = reporte_compuesto.mostrar()

        # Decorator
        reporte_decorado = ReporteBase(reporte)

        reporte_decorado = DecoradorMarcaAgua(
            reporte_decorado
        )

        reporte_decorado = DecoradorFirma(
            reporte_decorado,
            responsable=datos.get(
                "responsable",
                "Administrador"
            )
        )

        return reporte_decorado.generar()

    def generar_reporte_desde_db(
        self,
        db,
        tipo: str,
        fecha_inicio: datetime,
        fecha_fin: datetime,
        periodo: str,
        responsable: str
    ) -> dict:

        datos = obtener_datos_reporte(
            db=db,
            fecha_inicio=fecha_inicio,
            fecha_fin=fecha_fin
        )

        datos["responsable"] = responsable

        return self.generar_reporte(
            tipo=tipo,
            periodo=periodo,
            datos=datos
        )
