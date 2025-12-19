import pandas as pd

# Cargar el DataFrame
df = pd.read_csv("tips_ejemplo.csv")

# Información general
print("Primeras 5 filas:")
print(df.head(), "\n")

print("Tipos de datos de cada columna:")
print(df.dtypes, "\n")

print("Número de valores nulos por columna:")
print(df.isnull().sum(), "\n")

# Operaciones básicas
print("Filas y columnas:", df.shape)
print("Promedio de propina:", df["tip"].mean(), "\n")

print("Total de cuentas por día:")
print(df.groupby("day")["total_bill"].sum(), "\n")

# Crear nueva columna: porcentaje de propina
df["porcentaje_propina"] = (df["tip"] / df["total_bill"]) * 100

# Filtrar filas donde porcentaje de propina > 20%
df_propinas_20 = df[df["porcentaje_propina"] > 20]
print("Filas con porcentaje de propina > 20%:")
print(df_propinas_20, "\n")

# Guardar DataFrame con columna adicional
df.to_csv("analisis_propinas.csv", index=False)
print("Nuevo DataFrame guardado en 'analisis_propinas.csv'")
