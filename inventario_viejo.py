import os
import json

# Requerimiento 3: Cambio de persistencia a JSON
A_JSON = "datos_inv.json"

def p_pro(op, x, p, c, t, codigo_barras=""):
    # Requerimiento 4: Se agrega el parámetro obligatorio codigo_barras
    if op == 1:
        # VALIDACIÓN Y REGISTRO DE PRODUCTO
        if x == "" or p <= 0 or c < 0 or codigo_barras == "":
            print("Error: Datos inválidos.")
            return False
            
        # Requerimiento 2: IVA condicional (12% para Tecnología, 15% general)
        iva_tasa = 0.12 if t == "Tecnología" else 0.15
        iva = p * iva_tasa
        total_con_iva = p + iva
        
        if t == "Tecnología":
            p_final = total_con_iva - (total_con_iva * 0.10)
        else:
            p_final = total_con_iva
            
        # Requerimiento 3 y 4: Guardar en estructura JSON
        nuevo_prod = {
            "codigo_barras": codigo_barras,
            "nombre": x,
            "precio": p,
            "stock": c,
            "categoria": t,
            "precio_final": round(p_final, 2)
        }
        
        productos = []
        if os.path.exists(A_JSON):
            with open(A_JSON, "r") as f:
                try:
                    productos = json.load(f)
                except json.JSONDecodeError:
                    productos = []
                    
        productos.append(nuevo_prod)
        
        with open(A_JSON, "w") as f:
            json.dump(productos, f, indent=4)
        print("Producto guardado con éxito en JSON.")

    elif op == 2:
        # LECTURA Y DESPLIEGUE EN TABLA
        if not os.path.exists(A_JSON):
            print("No hay datos registrados.")
            return
            
        with open(A_JSON, "r") as f:
            try:
                productos = json.load(f)
            except json.JSONDecodeError:
                print("Error al leer el archivo JSON.")
                return

        print("--------------------------------------------------------------------------------")
        print("COD | PROD | PRECIO | STOCK | CAT | PRECIO FINAL")
        print("--------------------------------------------------------------------------------")
        for prod in productos:
            # Requerimiento 1: Alerta de stock crítico menor a 5 unidades
            alerta = " [ALERTA: STOCK CRÍTICO]" if prod["stock"] < 5 else ""
            print(f"{prod['codigo_barras']} | {prod['nombre']} | ${prod['precio']} | {prod['stock']} unidades{alerta} | {prod['categoria']} | ${prod['precio_final']}")
        print("--------------------------------------------------------------------------------")

    elif op == 3:
        # SIMULACIÓN DE REPORTES (Recalcular IVA)
        if not os.path.exists(A_JSON):
            return
            
        with open(A_JSON, "r") as f:
            try:
                productos = json.load(f)
            except json.JSONDecodeError:
                return

        sumatoria = 0
        for prod in productos:
            precio_base = prod["precio"]
            # Requerimiento 2: Lógica repetida de IVA para reporte
            iva_tasa = 0.12 if prod["categoria"] == "Tecnología" else 0.15
            iva_repetido = precio_base * iva_tasa
            sumatoria += iva_repetido
            
        print(f"Total de IVA acumulado en inventario: ${sumatoria:.2f}")

if __name__ == "__main__":
    print("--- SISTEMA DE INVENTARIO VIEJO V1.1 (MODIFICADO) ---")
    p_pro(1, "Laptop", 800.0, 3, "Tecnología", "CB-001")
    p_pro(1, "Cuaderno", 2.50, 50, "Útiles", "CB-002")
    p_pro(2, "", 0, 0, "")
    p_pro(3, "", 0, 0, "")