# ===========================================
# LIMPIEZA DE DATOS - CSV COLEGIOS
# ===========================================
import pandas as pd

# -----------------------------
# 1. Cargar el archivo
# -----------------------------
file_path = "colegio_limpio2(1).csv"   # cambia si el archivo está en otra ruta
df = pd.read_csv(file_path, sep=";", encoding="latin1")

print("Dataset cargado")
print("Dimensiones iniciales:", df.shape)
print("Primeras filas:")
print(df.head())

# -----------------------------
# 2. Eliminar duplicados
# -----------------------------
print("\n Eliminando duplicados...")
df = df.drop_duplicates()
print("Dimensiones después de quitar duplicados:", df.shape)

# -----------------------------
# 3. Manejo de valores nulos
# -----------------------------
# Ver resumen de nulos
print("\nValores nulos por columna:")
print(df.isna().sum())

# Estrategias de limpieza:
# - Eliminar columnas con más del 50% de nulos
threshold = 0.5
df = df.loc[:, df.isnull().mean() < threshold]

# - Rellenar nulos en numéricos con la mediana
num_cols = df.select_dtypes(include="number").columns
for col in num_cols:
    df[col] = df[col].fillna(df[col].median())

# - Rellenar nulos en texto/categóricos con "No especificado"
cat_cols = df.select_dtypes(include="object").columns
for col in cat_cols:
    df[col] = df[col].fillna("No especificado")

print("\n Limpieza de nulos realizada")

# -----------------------------
# 4. Normalización de texto
# -----------------------------
for col in cat_cols:
    df[col] = df[col].str.strip().str.lower()

print("\n Normalización de texto lista")

# -----------------------------
# 5. Guardar dataset limpio
# -----------------------------
output_file = "colegio_limpio_FINAL.csv"
df.to_csv(output_file, sep=";", index=False, encoding="utf-8")

print("\nArchivo limpio guardado como:", output_file)
print("Dimensiones finales:", df.shape)
