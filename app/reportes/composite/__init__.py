
from abc import ABC, abstractmethod
from typing import Any


class ComponenteReporte(ABC):
    """
    Componente base del patrón Composite.
    """

    @abstractmethod
    def mostrar(self) -> dict[str, Any]:
        pass


class SeccionReporte(ComponenteReporte):
    """
    Representa una sección individual del reporte.
    """

    def __init__(self, nombre: str, contenido: Any):
        self.nombre = nombre
        self.contenido = contenido

    def mostrar(self) -> dict[str, Any]:
        return {
            "nombre": self.nombre,
            "contenido": self.contenido
        }


class ReporteCompuesto(ComponenteReporte):
    """
    Representa un conjunto de secciones o subsecciones.
    """

    def __init__(self, nombre: str):
        self.nombre = nombre
        self.componentes: list[ComponenteReporte] = []

    def agregar(self, componente: ComponenteReporte):
        self.componentes.append(componente)

    def eliminar(self, componente: ComponenteReporte):
        self.componentes.remove(componente)

    def mostrar(self) -> dict[str, Any]:
        return {
            "nombre": self.nombre,
            "secciones": [
                componente.mostrar()
                for componente in self.componentes
            ]
        }
