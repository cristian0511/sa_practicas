import os

ARCHIVO_DATOS = "datos_inv.txt"
IVA_GENERAL = 0.15

def validar_producto(nombre: str, precio: float, stock: int) -> bool:
    if nombre == "" or precio <= 0 or stock < 0:
        print("Error: Datos inválidos.")
        return False
    return True

def calcular_iva(precio: float, tasa_iva: float = IVA_GENERAL) -> float:
    return precio * tasa_iva

def calcular_precio_final(precio_con_iva: float, categoria: str) -> float:
    if categoria == "Tecnología":
        return precio_con_iva - (precio_con_iva * 0.10)
    return precio_con_iva

def registrar_producto(nombre: str, precio: float, stock: int, categoria: str):
    if not validar_producto(nombre, precio, stock):
        return
        
    iva = calcular_iva(precio)
    total_con_iva = precio + iva
    precio_final = calcular_precio_final(total_con_iva, categoria)
    
    linea = f"{nombre},{precio},{stock},{categoria},{precio_final}\n"
    with open(ARCHIVO_DATOS, "a") as archivo:
        archivo.write(linea)
    print("Producto guardado con éxito.")

def listar_productos():
    if not os.path.exists(ARCHIVO_DATOS):
        print("No hay datos registrados.")
        return

    print("-" * 60)
    print("PROD | PRECIO | STOCK | CAT | PRECIO FINAL")
    print("-" * 60)
    
    with open(ARCHIVO_DATOS, "r") as archivo:
        for linea in archivo:
            datos = linea.strip().split(",")
            nombre = datos[0]
            precio = float(datos[1])
            stock = int(datos[2])
            categoria = datos[3]
            precio_final = float(datos[4])
            print(f"{nombre} | ${precio} | {stock} unidades | {categoria} | ${precio_final}")
    print("-" * 60)

def generar_reporte_iva():
    if not os.path.exists(ARCHIVO_DATOS):
        print("No hay datos registrados.")
        return
        
    sumatoria_iva = 0
    with open(ARCHIVO_DATOS, "r") as archivo:
        for linea in archivo:
            datos = linea.strip().split(",")
            precio_base = float(datos[1])
            sumatoria_iva += calcular_iva(precio_base)
            
    print(f"Total de IVA acumulado en inventario: ${sumatoria_iva:.2f}")

if __name__ == "__main__":
    print("--- SISTEMA DE INVENTARIO LIMPIO V2.0 ---")
    registrar_producto("Laptop", 800.0, 5, "Tecnología")
    registrar_producto("Cuaderno", 2.50, 50, "Útiles")
    listar_productos()
    generar_reporte_iva()