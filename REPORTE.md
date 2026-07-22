# 📊 Reporte de Deuda Técnica y Adaptabilidad del Software

**Asignatura:** Sistemas Ágiles  
**Integrantes:** Cristian Flores  
**Fecha:** 22 de Julio de 2026  

---

## 🔍 1. Diagnóstico de Calidad (Código Legacy)

Identificación de los 3 principales problemas de diseño encontrados en `inventario_viejo.py` utilizando conceptos de Clean Code:

1. **Problema 1 (Función Monstruo / Antipatrón Big Ball of Mud):** La función `p_pro()` concentra toda la lógica del sistema (validación, cálculo financiero, lectura/escritura de archivos y formateo de interfaz) en las líneas 7-80. Viola el Principio de Única Responsabilidad (SRP).
2. **Problema 2 (Código Duplicado - Violación de DRY):** La regla de cálculo del IVA y la lectura del archivo físico están duplicadas en los bloques `op == 1` y `op == 3`. Un cambio en el impuesto obliga a modificar la lógica en múltiples lugares.
3. **Problema 3 (Nombres Crípticos y Hardcoding):** Uso de variables no descriptivas (`x`, `p`, `c`, `t`, `A`, `datos1`) y valores numéricos quemados (0.15) directamente dentro del flujo de ejecución sin constante declarada.

---

## 📈 2. Mapeo de Dificultades para la Evolución (Evidencia Git)

Análisis del impacto técnico causado por los requerimientos sorpresa en el código legacy:

* ### 💸 Rama: `cambio-impuesto`
  * **Impacto encontrado:** Al intentar modificar la tasa del IVA al 12% para la categoría "Tecnología", el código ofreció alta resistencia. Debido a la duplicación de código (DRY), se tuvo que modificar la lógica en 2 secciones distintas (`op == 1` y `op == 3`). Al no existir una función centralizada de cálculo, aumentó el riesgo de incongruencia financiera.

* ### 📄 Rama: `cambio-json`
  * **Impacto encontrado:** La modificación del formato de almacenamiento rompió por completo los módulos de lectura (`op == 2`) y reportes (`op == 3`). Fue necesario reescribir más del 60% del script porque la lógica de parseo del archivo `.txt` (`split(",")`) estaba fuertemente acoplada a la presentación en consola.

* ### 🏷️ Rama: `codigo-barras`
  * **Impacto encontrado:** Agregar el parámetro `codigo_barras` obligó a alterar la firma de la función `p_pro()` y la estructura interna de guardado. Dado que la función recibe hasta 6 parámetros genéricos, la legibilidad del código se degradó drásticamente y rompió las llamadas previas que no enviaban dicho argumento.

---

## 🏗️ 3. Propuesta de Refactorización Inicial

Acciones arquitectónicas sugeridas para eliminar la deuda técnica utilizando Clean Code:

1. **Descomposición Modular (SRP):** Dividir la función `p_pro()` en funciones pequeñas y enfocadas: `validar_producto()`, `calcular_iva()`, `guardar_json()` y `listar_tabla()`.
2. **Desacoplamiento de Persistencia:** Separar la lectura/escritura del archivo JSON de la lógica de negocio y de la capa de presentación (interfaz de consola).
3. **Estandarización PEP 8:** Renombrar todas las variables a `snake_case` explícito, crear constantes globales para tasas de impuestos y configurar un archivo `config.py` o módulo independiente.

---

## 💡 4. Conclusiones del Equipo

* **Porcentaje estimado de deuda técnica en el script original (0% al 100%):** 85%
* **Reflexión ágil:** Un software rígido y con alta deuda técnica ralentiza drásticamente la velocidad del equipo en marcos como Scrum, ya que pequeños cambios de requerimientos generan refactorizaciones masivas imprevistas, rompen funcionalidades existentes y bloquean la entrega de valor continuo en cada Sprint.