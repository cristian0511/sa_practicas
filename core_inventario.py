import os
import json
from config import ARCHIVO_JSON, IVA_GENERAL, IVA_TECNOLOGIA

def validar_producto(codigo_barras: str, nombre: str, precio: float, stock: int) -> bool:
    return not (codigo_barras == "" or nombre == "" or precio <= 0 or stock < 0)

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

def guardar_nuevo_producto(codigo_barras: str, nombre: str, precio: float, stock: int, categoria: str) -> bool:
    if not validar_producto(codigo_barras, nombre, precio, stock):
        return False
        
    iva = calcular_iva(precio, categoria)
    precio_final = calcular_precio_final(precio + iva, categoria)
    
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
    return True