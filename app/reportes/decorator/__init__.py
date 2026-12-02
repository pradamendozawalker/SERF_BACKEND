
from abc import ABC, abstractmethod
from typing import Any


class Reporte(ABC):
    """
    Interfaz base para los reportes.
    """

    @abstractmethod
    def generar(self) -> dict[str, Any]:
        pass


class ReporteBase(Reporte):
    """
    Reporte financiero básico.
    """

    def __init__(self, contenido: dict[str, Any]):
        self.contenido = contenido

    def generar(self) -> dict[str, Any]:
        return self.contenido


class DecoradorReporte(Reporte):
    """
    Decorador base.
    Permite añadir funcionalidades al reporte.
    """

    def __init__(self, reporte: Reporte):
        self.reporte = reporte

    def generar(self) -> dict[str, Any]:
        return self.reporte.generar()


class DecoradorMarcaAgua(DecoradorReporte):
    """
    Añade una marca de agua al reporte.
    """

    def generar(self) -> dict[str, Any]:
        resultado = self.reporte.generar()

        resultado["marca_agua"] = "CONFIDENCIAL"

        return resultado


class DecoradorFirma(DecoradorReporte):
    """
    Añade información de firma al reporte.
    """

    def __init__(
        self,
        reporte: Reporte,
        responsable: str
    ):
        super().__init__(reporte)
        self.responsable = responsable

    def generar(self) -> dict[str, Any]:
        resultado = self.reporte.generar()

        resultado["firma"] = {
            "responsable": self.responsable,
            "estado": "Pendiente de firma"
        }

        return resultado
