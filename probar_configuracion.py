from decimal import Decimal

from app.configuracion.configuracion_global import ConfiguracionGlobal

configuracion1 = ConfiguracionGlobal()
configuracion2 = ConfiguracionGlobal()

print("¿Es la misma instancia?", configuracion1 is configuracion2)

resultado = configuracion1.convertir_a_corporativa(
    Decimal("100"),
    "PEN"
)

print("Importe convertido:", resultado)
print("Moneda corporativa:", configuracion1.moneda_corporativa)