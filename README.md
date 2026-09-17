# Reporte de Deuda Técnica y Adaptabilidad del Software
**Asignatura:** Sistemas Ágiles
**Integrantes:** Cristhian Patricio Flores Torres
**Fecha:** 2026-09-17

## 1. Diagnóstico de Calidad (Código Legacy)
Identifiquen y describan brevemente los 3 principales problemas de diseño encontrados en el archivo `archivo_viejo.py` utilizando los conceptos de calidad de codigo vistos en clase:
1. **Problema 1:** Hardcoding / Valores quemados. El IVA del 15% está escrito directamente en la lógica interna (en las funciones de registro y reportes), lo que viola el principio de mantenibilidad
2. **Problema 2:** Codigo duplicado. La lógica para calcular y acumular el IVA se repite idéntica en varias secciones del script en lugar de estar centralizada en una función reutilizable[cite: 2].
3. **Problema 3:** Nombres de variables crípticos. Se utilizan identificadores poco descriptivos como `x`, `p`, `c`, `t`, `A`, `l`, o `datos1`, lo que dificulta severamente la lectura y comprensión del código

## 2. Mapeo de Dificultades para la Evolución (Evidencia Git)
Expliquen qué sucedió cuando intentaron aplicar los cambios sorpresa solicitados por el docente en cada una de sus ramas. Justifiquen el impacto técnico basándose en cuántas funciones o líneas de código se vieron afectada

* ### Rama: `cambio-impuesto`
  **Impacto encontrado:** Al estar el IVA hardcodeado en múltiples lugares del script, cambiar el porcentaje requirió modificar manualmente varias líneas de código, evidenciando una alta fragilidad ante cambios fiscales simples

* ### Rama: `cambio-json`
  **Impacto encontrado:** El sistema dependía totalmente de la lectura por comas de un archivo plano (`.txt`). Cambiar a formato JSON rompió toda la lógica de almacenamiento y lectura, obligando a reescribir los bloques de persistencia

* ### Rama: `codigo-barras`
  **Impacto encontrado:** Agregar un campo obligatorio nuevo (`codigo_barras`) al inicio de cada registro alteró la estructura posicional del split por comas (`datos1[0]`, `datos1[1]`), desconfigurando todos los índices previos

## 3. Propuesta de Refactorización Inicial
Si tuvieran que rediseñar este módulo utilizando principios de **Código Limpio (Clean Code)**, enumeren qué 3 acciones principales tomarían para eliminar la deuda técnica[cite: 2]:
1. Extraer los valores constantes (como el porcentaje de IVA) a variables globales o de configuración.
2. Aplicar encapsulamiento creando clases u objetos para el manejo de productos en lugar de arreglos planos por posiciones.
3. Modularizar las funciones grandes en funciones pequeñas con una sola responsabilidad (principio SRP).

## 4. Conclusiones del Equipo
* **Porcentaje estimado de deuda técnica en el script original (0% al 100%):** [85%]
* **Reflexión ágil:** Un software rígido y con alta deuda técnica frena drásticamente la velocidad de entrega en marcos ágiles porque cada cambio pequeño introduce efectos colaterales e incrementa el tiempo de pruebas
