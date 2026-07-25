import os
from dataclasses import dataclass

# Constantes del sistema
ARCHIVO_INVENTARIO = "datos_inv.txt"
IVA_GENERAL = 0.15

# ==============================================================================
# PASO 1: Reemplazar estructuras de datos por objetos (@dataclass)
# ==============================================================================
@dataclass
class Producto:
    nombre: str
    precio: float
    stock: int
    categoria: str
    precio_final: float = 0.0


# ==============================================================================
# PASO 8: Extraer los mensajes del sistema (Centralización)
# ==============================================================================
def mostrar_mensaje_error():
    print("Datos inválidos.")

def mostrar_mensaje_exito():
    print("Producto registrado.")


# ==============================================================================
# PASO 7: Extraer la verificación de existencia del archivo
# ==============================================================================
def existe_archivo() -> bool:
    return os.path.exists(ARCHIVO_INVENTARIO)


# ==============================================================================
# PASO 2: Refactorizar la lectura de productos (Devuelve objetos Producto)
# ==============================================================================
def leer_productos() -> list[Producto]:
    if not existe_archivo():  # Paso 7 aplicado aquí
        return []
        
    productos = []
    with open(ARCHIVO_INVENTARIO, "r") as archivo:
        for linea in archivo:
            nombre, precio, stock, categoria, precio_final = linea.strip().split(",")
            productos.append(
                Producto(
                    nombre=nombre,
                    precio=float(precio),
                    stock=int(stock),
                    categoria=categoria,
                    precio_final=float(precio_final)
                )
            )
    return productos


# ==============================================================================
# Funciones auxiliares de cálculo financiero
# ==============================================================================
def calcular_iva(precio: float) -> float:
    return precio * IVA_GENERAL

def calcular_precio_final(producto: Producto) -> float:
    total_con_iva = producto.precio + calcular_iva(producto.precio)
    if producto.categoria == "Tecnología":
        return total_con_iva - (total_con_iva * 0.10)
    return total_con_iva


# ==============================================================================
# PASO 6: Separar responsabilidades (Guardar solo almacena / Registrar procesa)
# ==============================================================================
def guardar_producto(producto: Producto):
    """Únicamente se encarga de almacenar la información en el archivo."""
    linea = f"{producto.nombre},{producto.precio},{producto.stock},{producto.categoria},{producto.precio_final}\n"
    with open(ARCHIVO_INVENTARIO, "a") as archivo:
        archivo.write(linea)
    mostrar_mensaje_exito()  # Paso 8 aplicado aquí

def registrar_producto(nombre: str, precio: float, stock: int, categoria: str):
    """Calcula el precio final e invoca la función de almacenamiento."""
    if nombre == "" or precio <= 0 or stock < 0:
        mostrar_mensaje_error()  # Paso 8 aplicado aquí
        return
        
    # Se crea la instancia básica del objeto Producto
    producto = Producto(nombre=nombre, precio=precio, stock=stock, categoria=categoria)
    
    # Se calcula el precio final antes de invocar la persistencia (Paso 6)
    producto.precio_final = calcular_precio_final(producto)
    
    # Se almacena el objeto
    guardar_producto(producto)


# ==============================================================================
# PASO 5: Extraer un método para mostrar productos
# ==============================================================================
def mostrar_producto(producto: Producto):
    print(
        f"{producto.nombre} | "
        f"${producto.precio} | "
        f"{producto.stock} unidades | "
        f"{producto.categoria} | "
        f"${producto.precio_final:.2f}"
    )


# ==============================================================================
# PASO 3: Simplificar el acceso a los datos (Notación de objetos)
# ==============================================================================
def listar_productos():
    productos = leer_productos()
    if not productos:
        print("No hay datos registrados.")
        return

    print("--------------------------------------------------")
    print("PROD | PRECIO | STOCK | CAT | PRECIO FINAL")
    print("--------------------------------------------------")
    for producto in productos:
        # Se usa producto.nombre en lugar de producto["nombre"] (Paso 3 y Paso 5)
        mostrar_producto(producto)
    print("--------------------------------------------------")


# ==============================================================================
# PASO 4: Actualizar el reporte de IVA (Adaptación a objetos Producto)
# ==============================================================================
def reporte_iva():
    productos = leer_productos()
    if not productos:
        print("No hay datos para calcular el IVA.")
        return

    # Uso de la propiedad producto.precio con generadores (Paso 4)
    total_iva = sum(
        calcular_iva(producto.precio)
        for producto in productos
    )
    print(f"Total de IVA acumulado en inventario: ${total_iva:.2f}")


# ==============================================================================
# Bloque de ejecución principal
# ==============================================================================
if __name__ == "__main__":
    print("--- SISTEMA DE INVENTARIO CON OBJETOS Y CLEAN CODE ---")
    
    # 1. Registrar productos de prueba
    registrar_producto("Laptop", 800.0, 5, "Tecnología")
    registrar_producto("Cuaderno", 2.50, 50, "Útiles")
    
    # 2. Listar productos desde objetos
    listar_productos()
    
    # 3. Mostrar reporte fiscal
    reporte_iva()