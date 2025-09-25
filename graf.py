# ===========================================
# VISUALIZACIONES DE TENDENCIAS Y PROBLEMAS
# ===========================================
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# -----------------------------
# 1. Cargar el dataset limpio
# -----------------------------
file_path = "colegio_limpio_FINAL.csv"
df = pd.read_csv(file_path, sep=";", encoding="utf-8")

print("✅ Dataset cargado")
print("Dimensiones:", df.shape)
print(df.head())

# -----------------------------
# 2. Crear carpeta de salida
# -----------------------------
out_dir = "graficos_tendencias"
os.makedirs(out_dir, exist_ok=True)

# -----------------------------
# 3. Valores nulos por columna
# -----------------------------
null_counts = df.isna().sum().sort_values(ascending=False)

plt.figure(figsize=(10,5))
sns.barplot(x=null_counts.index[:15], y=null_counts.values[:15], palette="viridis")
plt.xticks(rotation=90)
plt.title("Top 15 columnas con más valores nulos")
plt.ylabel("Cantidad de nulos")
plt.tight_layout()
plt.savefig(os.path.join(out_dir,"nulos_top15.png"))
plt.close()

# -----------------------------
# 4. Histogramas de variables numéricas
# -----------------------------
numeric_cols = df.select_dtypes(include="number").columns.tolist()

for c in numeric_cols[:5]:   # máximo 5 primeras numéricas
    plt.figure(figsize=(8,4))
    sns.histplot(df[c], kde=True, bins=30, color="skyblue")
    plt.title(f"Distribución de {c}")
    plt.xlabel(c)
    plt.ylabel("Frecuencia")
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, f"hist_{c}.png"))
    plt.close()

# -----------------------------
# 5. Matriz de correlación
# -----------------------------
if len(numeric_cols) >= 2:
    corr = df[numeric_cols].corr()
    plt.figure(figsize=(8,6))
    sns.heatmap(corr, annot=True, cmap="coolwarm", center=0)
    plt.title("Matriz de correlación entre variables numéricas")
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir,"correlacion_heatmap.png"))
    plt.close()

# -----------------------------
# 6. Boxplot para outliers
# -----------------------------
if numeric_cols:
    plt.figure(figsize=(6,4))
    sns.boxplot(x=df[numeric_cols[0]], color="lightblue")
    plt.title(f"Boxplot de {numeric_cols[0]} (detección de valores atípicos)")
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir,f"boxplot_{numeric_cols[0]}.png"))
    plt.close()

# -----------------------------
# 7. Preguntas categóricas
# -----------------------------
preg_cols = [c for c in df.columns if "preg" in c.lower() or "respuesta" in c.lower()][:3]
for c in preg_cols:
    plt.figure(figsize=(8,4))
    vc = df[c].astype(str).value_counts().head(10)
    sns.barplot(x=vc.index, y=vc.values, palette="Set2")
    plt.xticks(rotation=45)
    plt.title(f"Distribución de respuestas en {c}")
    plt.ylabel("Frecuencia")
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, f"dist_{c}.png"))
    plt.close()

print("\n Gráficos generados en la carpeta:", out_dir)
