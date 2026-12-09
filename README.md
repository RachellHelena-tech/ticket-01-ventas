# Limpieza y Reporte de Ventas — NovaShop Latam (Ticket #001)

Script en Python para automatizar la limpieza de un registro crudo de pedidos de comercio electrónico y calcular los ingresos reales por categoría.

## Problema de negocio
El sistema exportó el archivo `ventas_sucias.csv` con inconsistencias que impedían calcular las ventas reales:
- Registros exactamente duplicados.
- Nombres de categorías y estados con espacios extra y mezcla de mayúsculas/minúsculas.
- Valores monetarios mezclados con el símbolo `$` y textos inválidos (`error`).
- Pedidos en estado `Cancelado` que no debían sumarse a los ingresos.

## Qué hace el script (`analizar_ventas.py`)
1. **Deduplicación:** Elimina filas repetidas mediante `drop_duplicates()`.
2. **Estandarización:** Limpia espacios en blanco y normaliza el formato de texto en `categoria` y `estado`.
3. **Limpieza numérica:** Remueve el símbolo `$` y convierte la columna `monto` a formato numérico, descartando valores corruptos.
4. **Filtrado y agregación:** Conserva únicamente pedidos con estado `completado` y agrupa los ingresos totales por categoría.

## Principales hallazgos
- De los **7 registros originales**, **4 pedidos** resultaron válidos y completados (se descartaron 1 duplicado, 1 cancelado y 1 registro con error de monto).
- **Ingresos totales validados:** $440.50 USD.
- **Categoría líder:** Electrónica ($250.00), seguida de Ropa ($105.00) y Hogar ($85.50).

## Tecnologías y ejecución
- **Herramientas:** Python 3, Pandas.
- **Ejecución:**
  ```bash
  pip install pandas
  python analizar_ventas.py