import pandas as pd
from scipy.stats import chi2_contingency

# 📂 Nueva ruta del archivo Excel
archivo = r"C:\Users\mejia\OneDrive\Documentos\SimulacionU2.xlsx"
print(f"📂 Leyendo archivo desde: {archivo}")

# Leer el archivo Excel
datos = pd.read_excel(archivo)

# Mostrar los primeros registros para verificar
print("\nDatos leídos del archivo:")
print(datos.head())

# 1️⃣ Tabla de frecuencias observadas con totales
tabla_observada = pd.crosstab(datos["Grupo de edad"], datos["Género favorito"], margins=True)
tabla_observada.rename(index={"All": "Total"}, columns={"All": "Total"}, inplace=True)
print("\n📊 TABLA DE FRECUENCIAS OBSERVADAS (con totales):")
print(tabla_observada)

# 2️⃣ Tabla de frecuencias esperadas
tabla_sin_totales = pd.crosstab(datos["Grupo de edad"], datos["Género favorito"])
chi2, p, dof, esperadas = chi2_contingency(tabla_sin_totales)
tabla_esperada = pd.DataFrame(esperadas, index=tabla_sin_totales.index, columns=tabla_sin_totales.columns)

# Agregar totales
tabla_esperada["Total"] = tabla_esperada.sum(axis=1)
total_filas = tabla_esperada.sum(axis=0)
tabla_esperada.loc["Total"] = total_filas
print("\n📊 TABLA DE FRECUENCIAS ESPERADAS (con totales):")
print(tabla_esperada.round(2))

# 3️⃣ Tabla de contribuciones al chi-cuadrado
contribuciones = (tabla_sin_totales - tabla_esperada.iloc[:-1, :-1])**2 / tabla_esperada.iloc[:-1, :-1]
contribuciones["Total"] = contribuciones.sum(axis=1)
contrib_total = contribuciones.sum(axis=0)
contribuciones.loc["Total"] = contrib_total
print("\n📊 TABLA DE CONTRIBUCIONES AL CHI-CUADRADO (con totales):")
print(contribuciones.round(2))

# Resultado final
print("\nRESULTADOS DE LA PRUEBA CHI-CUADRADO:")
print(f"Chi-cuadrado calculado = {chi2:.4f}")
print(f"Grados de libertad = {dof}")
print(f"Valor p = {p:.6f}")

alpha = 0.05
if p < alpha:
    print("❌ Se rechaza la hipótesis nula (hay diferencia significativa).")
else:
    print("✅ No se rechaza la hipótesis nula (no hay diferencia significativa).")
