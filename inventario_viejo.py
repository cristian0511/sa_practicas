import os
import json

ARCHIVO_JSON = "datos_inv.json"
IVA_GENERAL = 0.15
IVA_TECNOLOGIA = 0.12

def validar_producto(codigo_barras: str, nombre: str, precio: float, stock: int) -> bool:
    if codigo_barras == "" or nombre == "" or precio <= 0 or stock < 0:
        print("Error: Datos inválidos.")
        return False
    return True

def calcular_iva(precio: float, categoria: str) -> float:
    tasa = IVA_TECNOLOGIA if categoria == "Tecnología" else IVA_GENERAL
    return precio * tasa

def calcular_precio_final(precio_con_iva: float, categoria: str) -> float:
    if categoria == "Tecnología":
        return precio_con_iva - (precio_con_iva * 0.10)
    return precio_con_iva

def leer_repositorio_json() -> list:
    if not os.path.exists(ARCHIVO_JSON):
        return []
    with open(ARCHIVO_JSON, "r") as archivo:
        try:
            return json.load(archivo)
        except json.JSONDecodeError:
            return []

def registrar_producto(codigo_barras: str, nombre: str, precio: float, stock: int, categoria: str):
    if not validar_producto(codigo_barras, nombre, precio, stock):
        return
        
    iva = calcular_iva(precio, categoria)
    total_con_iva = precio + iva
    precio_final = calcular_precio_final(total_con_iva, categoria)
    
    nuevo_producto = {
        "codigo_barras": codigo_barras,
        "nombre": nombre,
        "precio": precio,
        "stock": stock,
        "categoria": categoria,
        "precio_final": round(precio_final, 2)
    }
    
    productos = leer_repositorio_json()
    productos.append(nuevo_producto)
    
    with open(ARCHIVO_JSON, "w") as archivo:
        json.dump(productos, archivo, indent=4)
    print(f"Producto '{nombre}' guardado con éxito en JSON.")

def listar_productos():
    productos = leer_repositorio_json()
    if not productos:
        print("No hay datos registrados.")
        return

    print("-" * 80)
    print("COD | PROD | PRECIO | STOCK | CAT | PRECIO FINAL")
    print("-" * 80)
    
    for prod in productos:
        alerta_stock = " [ALERTA: STOCK CRÍTICO]" if prod["stock"] < 5 else ""
        print(f"{prod['codigo_barras']} | {prod['nombre']} | ${prod['precio']} | "
              f"{prod['stock']} unidades{alerta_stock} | {prod['categoria']} | ${prod['precio_final']}")
    print("-" * 80)

def generar_reporte_iva():
    productos = leer_repositorio_json()
    sumatoria_iva = sum(calcular_iva(p["precio"], p["categoria"]) for p in productos)
    print(f"Total de IVA acumulado en inventario (JSON): ${sumatoria_iva:.2f}")

if __name__ == "__main__":
    print("--- SISTEMA DE INVENTARIO EVOLUCIONADO JSON V3.0 ---")
    registrar_producto("78910", "Laptop Pro", 1000.0, 3, "Tecnología")
    registrar_producto("11121", "Mouse Óptico", 20.0, 10, "Tecnología")
    registrar_producto("31415", "Enciclopedia", 45.0, 2, "Útiles")
    
    listar_productos()
    generar_reporte_iva()