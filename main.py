from core_inventario import guardar_nuevo_producto, leer_repositorio_json, calcular_iva

def ejecutar_registro(codigo: str, nombre: str, precio: float, stock: int, cat: str):
    exito = guardar_nuevo_producto(codigo, nombre, precio, stock, cat)
    if exito:
        print(f"Producto '{nombre}' registrado correctamente.")

def mostrar_inventario():
    productos = leer_repositorio_json()
    if not productos:
        print("Inventario vacío.")
        return
        
    print("\n" + "="*85)
    print("COD BARRAS | PRODUCTO | PRECIO BASE | STOCK | CATEGORÍA | PRECIO NETO")
    print("="*85)
    for p in productos:
        alerta = " [⚠️ STOCK CRÍTICO]" if p["stock"] < 5 else ""
        print(f"{p['codigo_barras']:10} | {p['nombre']:8} | ${p['precio']:10.2f} | "
              f"{str(p['stock'])+alerta:14} | {p['categoria']:10} | ${p['precio_final']:10.2f}")
    print("="*85)

def mostrar_reporte_financiero():
    productos = leer_repositorio_json()
    total_iva = sum(calcular_iva(p["precio"], p["categoria"]) for p in productos)
    print(f"\n📢 Resumen Fiscal - Total IVA Acumulado: ${total_iva:.2f}")

if __name__ == "__main__":
    print("🚀 INICIANDO SISTEMA DE INVENTARIO MODULARIZADO CLEAN CODE 🚀")
    ejecutar_registro("99901", "Teclado", 45.00, 12, "Tecnología")
    ejecutar_registro("99902", "Monitor", 180.00, 1, "Tecnología")
    
    mostrar_inventario()
    mostrar_reporte_financiero()