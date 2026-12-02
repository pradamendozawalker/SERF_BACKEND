
class ReporteFinancieroBuilder:

    def __init__(self):
        self._reporte = {}
        self._reiniciar()

    def _reiniciar(self):
        self._reporte = {
            "titulo": "",
            "periodo": "",
            "resumen": {},
            "secciones": [],
            "conclusiones": []
        }

    def establecer_titulo(self, titulo: str):
        self._reporte["titulo"] = titulo
        return self

    def establecer_periodo(self, periodo: str):
        self._reporte["periodo"] = periodo
        return self

    def agregar_resumen(self, resumen: dict):
        self._reporte["resumen"] = resumen
        return self

    def agregar_seccion(self, nombre: str, contenido):
        self._reporte["secciones"].append({
            "nombre": nombre,
            "contenido": contenido
        })
        return self

    def agregar_conclusion(self, conclusion: str):
        self._reporte["conclusiones"].append(conclusion)
        return self

    def obtener_reporte(self):
        reporte_final = self._reporte
        self._reiniciar()
        return reporte_final
