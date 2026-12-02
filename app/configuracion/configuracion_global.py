
from decimal import Decimal


class ConfiguracionGlobal:

    _instancia = None

    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)

        return cls._instancia

    def __init__(self):
        if not hasattr(self, "_inicializado"):
            self.moneda_corporativa = "EUR"
            self.formato_fecha = "%d/%m/%Y"

            # Tasas de demostración configurables.
            # Indican cuántos EUR equivale a una unidad
            # de la moneda indicada.
            self.tasas_conversion = {
                "EUR": Decimal("1"),
                "CNY": Decimal("0.13"),
                "PEN": Decimal("0.25")
            }

            self._inicializado = True

    def configurar_moneda_corporativa(self, moneda: str):
        self.moneda_corporativa = moneda.upper()

    def configurar_tasa(
        self,
        moneda_origen: str,
        tasa: Decimal
    ):
        if tasa <= 0:
            raise ValueError("La tasa debe ser mayor que cero")

        self.tasas_conversion[moneda_origen.upper()] = tasa

    def convertir_a_corporativa(
        self,
        importe: Decimal,
        moneda_origen: str
    ) -> Decimal:

        moneda_origen = moneda_origen.upper()

        if moneda_origen not in self.tasas_conversion:
            raise ValueError(
                f"No existe una tasa configurada para {moneda_origen}"
            )

        tasa = self.tasas_conversion[moneda_origen]

        importe_convertido = importe * tasa

        return importe_convertido.quantize(Decimal("0.01"))
