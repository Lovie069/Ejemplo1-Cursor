import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import skew, kurtosis, mode

# 1. Pedirle al usuario la ruta del archivo csv
archivo = input("Ingrese la ruta del archivo XLSX: ").strip().strip('"').strip("'")

try:
    # 2. Leer el archivo csv
    df = pd.read_excel(archivo)
except FileNotFoundError:
    print(f"No se encontró el archivo: {archivo}")
    exit(1)
except Exception as e:
    print(f"Ocurrió un error al leer el archivo: {e}")
    exit(1)

# Suponemos que las columnas 'INICIO' y 'Valor' existen en el archivo
if "INICIO" not in df.columns or "Valor" not in df.columns:
    print("Las columnas 'INICIO' y 'Valor' deben estar presentes en el archivo.")
    exit(1)

valores = df["Valor"].dropna()

# 3. Calcular estadísticas básicas
promedio = valores.mean()
mediana = valores.median()
# scipy.stats.mode devuelve el valor de la moda y la cantidad de veces, seleccionamos solo el valor
try:
    moda = mode(valores, keepdims=True).mode[0]
except Exception:
    moda = "No disponible"

desviacion = valores.std()
coef_variacion = (desviacion / promedio) if promedio != 0 else np.nan
asimetria = skew(valores)
curtosis = kurtosis(valores)
# Para correlación, solo si las columnas tienen varianza.
if df["INICIO"].std() != 0 and df["Valor"].std() != 0:
    correlacion = df["INICIO"].corr(df["Valor"])
else:
    correlacion = np.nan

# 4. Mostrar las estadísticas en la consola
print("\nEstadísticas básicas de la columna 'Valor':")
print(f"Promedio: {promedio}")
print(f"Mediana: {mediana}")
print(f"Moda: {moda}")
print(f"Desviación estándar: {desviacion}")
print(f"Coeficiente de variación: {coef_variacion}")
print(f"Asimetría: {asimetria}")
print(f"Curtosis: {curtosis}")
print(f"Coeficiente de correlación (INICIO vs Valor): {correlacion}")

# 5. Trazar un gráfico de barras para INICIO y Valor
plt.figure(figsize=(10, 6))
plt.bar(df["INICIO"], df["Valor"], color='skyblue')
plt.xlabel("INICIO")
plt.ylabel("Valor")
plt.title("Gráfico de barras de INICIO vs Valor")
plt.tight_layout()

# 6. Mostrar el gráfico
plt.show()

# 7. Informar al usuario 
print("\nEl análisis ha finalizado. ¡Programa terminado con éxito!")
