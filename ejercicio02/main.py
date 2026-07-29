# ---------------------------------------
# Reglas de cálculo de tarifas
# ---------------------------------------
def calcular_tarifa_normal(consumo):
 return consumo * 1.00

def calcular_tarifa_estudiante(consumo):
 return consumo * 0.80

def calcular_tarifa_docente(consumo):
 return consumo * 0.70

def calcular_tarifa_institucional(consumo):
 return consumo * 0.60

# ---------------------------------------
# Registro de tarifas disponibles
# ---------------------------------------

TARIFAS = {
    "normal": calcular_tarifa_normal,
    "estudiante": calcular_tarifa_estudiante,
    "docente": calcular_tarifa_docente,
    "institucional": calcular_tarifa_institucional
}
# ---------------------------------------
# Cálculo de la tarifa
# ---------------------------------------
def calcular_tarifa(tipo_cliente, consumo):
    tarifa = TARIFAS.get(tipo_cliente)
    if tarifa is None:
        return consumo
    return tarifa(consumo)

# ---------------------------------------
# Presentación de la información
# ---------------------------------------

def mostrar_tarifa(nombre, tipo_cliente, consumo):
    tarifa = calcular_tarifa(tipo_cliente, consumo)
    print("Cliente:", nombre)
    print("Tipo:", tipo_cliente)
    print("Consumo:", consumo)
    print("Tarifa final:", tarifa)
    print()
    
# ---------------------------------------
# Programa principal
# ---------------------------------------

mostrar_tarifa("Ana", "normal", 100)
print("-----------------------------------")

mostrar_tarifa("Luis", "estudiante", 100)
print("-----------------------------------")

mostrar_tarifa("Carlos", "docente", 100)
print("-----------------------------------")

mostrar_tarifa("Lucia", "institucional", 100)