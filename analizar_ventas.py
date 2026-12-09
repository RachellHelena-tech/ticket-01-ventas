import pandas as pd

# 1. Leer el archivo original
df = pd.read_csv("ventas_sucias.csv")

# 2. Eliminar filas exactamente duplicadas (como el pedido 102)
df = df.drop_duplicates()

# 3. Quitar espacios en blanco a los lados y unificar mayúsculas/minúsculas
df["categoria"] = df["categoria"].str.strip().str.capitalize()
df["estado"] = df["estado"].str.strip().str.lower()

# 4. Limpiar el símbolo '$' y convertir la columna monto a números reales
df["monto"] = df["monto"].astype(str).str.replace("$", "", regex=False).str.strip()
df["monto"] = pd.to_numeric(df["monto"], errors="coerce")

# 5. Quedarnos solo con ventas completadas y con monto numérico válido
df_limpio = df[(df["estado"] == "completado") & (df["monto"].notna())]

# 6. Agrupar por categoría y sumar los ingresos
resumen = df_limpio.groupby("categoria", as_index=False)["monto"].sum()
resumen = resumen.rename(columns={"monto": "ingresos_totales"})

# 7. Exportar ambos archivos listos para entregar al gerente
df_limpio.to_csv("ventas_limpias.csv", index=False)
resumen.to_csv("resumen_categorias.csv", index=False)

print("Reporte generado con éxito:")
print(resumen)
