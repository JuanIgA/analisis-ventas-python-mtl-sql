import sqlite3
import pandas as pd
import matplotlib.pyplot as plt


# 1- SQL → filtra y agrupa (obtiene datos)
# 2- PANDAS → calcula y analiza (transforma y calcula)
# 3- Matplotlib → le dá imágen (comunica datos)

#Crear conexión
conexion = sqlite3.connect("ventas.db")

#Crear cursor
cursor = conexion.cursor()

#Eliminar la tabla si ya existe (para evitar duplicados al ejecutar varias veces)
cursor.execute("DROP TABLE IF EXISTS ventas")

#Ejecutar sql
cursor.execute ("""
CREATE TABLE ventas (
    producto TEXT,
    categoria TEXT,
    precio INTEGER,
    cantidad INTEGER,
    Ciudad TEXT
)
""")

#Ingresamos valores
cursor.execute ("""
INSERT INTO ventas VALUES
    ("Laptop","Tech",1000,2,"Buenos Aires"),
    ("Mouse","Tech",20,10,"Córdoba"),
    ("Teclado","Tech",50,5,"Rosario"),
    ("Silla","Hogar",150,3,"Mendoza"),
    ("Escritorio","Hogar",300,1,"Buenos Aires")
""")

#Guardar cambios
conexion.commit()

#-----------------------------------------------------------------------------------------------------------------------------

#Definimos ingresos
df = pd.read_sql_query("""
SELECT Ciudad, SUM(precio * cantidad) AS Ingresos
FROM ventas
GROUP BY Ciudad
""", conexion)

# Calcular porcentaje
df["Porcentaje"] = df["Ingresos"] / df["Ingresos"].sum() * 100

#-----------------------------------------------------------------------------------------------------------------------------

# Ordenar de mayor a menor
df = df.sort_values(by="Porcentaje", ascending=False)

print("\nIngresos por ciudad:")
print(df)

# Gráfico
plt.figure(figsize=(8,5))

plt.bar(df["Ciudad"], df["Porcentaje"])

plt.title("Distribución porcentual de ingresos por ciudad")
plt.xlabel("Ciudad")
plt.ylabel("Porcentaje (%)")

plt.show()

#Cerrar conexión
conexion.close()