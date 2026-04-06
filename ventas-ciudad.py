import sqlite3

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
    ciudad TEXT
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

# IMPORTANTE:
# 1-SELECT → Qué quiero ver
# 2-FROM → De dónde saco los datos
# 3-ORDER BY → Cómo organizo esos datos
# 4-LIMIT 1 → Cuántos resultados quiero
# 5-GROUP BY → Agrupar datos por algo
# 6- SUM(precio*cantidad) AS ingresos → “Calculá esto… y llamalo ingresos”

#-------------------------------------------------------------------------------------------------------------------------------------------

#1- ¿Qué ciudad genera más ingresos?

# IMPORTANTE:
# 1-SELECT → Qué quiero ver
# 2-FROM → De dónde saco los datos
# 3-ORDER BY → Cómo organizo esos datos
# 4-LIMIT 1 → Cuántos resultados quiero
# 5-GROUP BY → Agrupar datos por algo
# 6- SUM(precio*cantidad) AS ingresos → “Calculá esto… y llamalo ingresos”


cursor.execute("""
SELECT ciudad, SUM(precio*cantidad) AS Ingresos 
        FROM ventas
        GROUP BY ciudad
        ORDER BY Ingresos DESC
        LIMIT 1
""")

resultado = cursor.fetchall()

print("\nLa ciudad con más ingresos es: ", )
for ciudad, ingresos in resultado:
    print(f"{ciudad}: ${ingresos}")

#-------------------------------------------------------------------------------------------------------------------------------------------

#2- ¿Cuánto vende cada ciudad?

cursor.execute("""
SELECT ciudad, SUM(precio*cantidad) AS Ingresos 
        FROM ventas
        GROUP BY ciudad
        ORDER BY Ingresos DESC
""")

resultado = cursor.fetchall()

print("\nLos ingresos de cada ciudad son: ", )
for ciudad, ingresos in resultado:
    print(f"{ciudad}: ${ingresos}")

#-------------------------------------------------------------------------------------------------------------------------------------------

#3- ¿Qué porcentaje del total representa cada ciudad?

cursor.execute("""
SELECT 
        ciudad, 
        SUM(precio*cantidad) * 100.0 /
        (SELECT SUM(precio*cantidad) FROM ventas) AS porcentaje
        FROM ventas
        GROUP BY ciudad      
""")

resultado_porcentaje = cursor.fetchall()

print("\nEL aporte porcentual de cada ciudad son: ", )
for ciudad, porcentaje in resultado_porcentaje:
    print(f"{ciudad}: {porcentaje:.2f}%")
    
#Guardar cambios
conexion.commit()

#Cerrar conexión
conexion.close()

#-------------------------------------------------------------------------------------------------------------------------------------------

#Gráfico de ventas:

import matplotlib.pyplot as plt

#Separamos datos:
ciudades = []
porcentajes = []

for fila in resultado:
    ciudades.append(fila[0])
    porcentajes.append(round(fila[1], 2))
    
#Creamos gráfico:
explode = [0.1 if p == max(porcentajes) else 0 for p in porcentajes]

#Damos color:
colores = ["#F09D03", "#2A4FF5", "#00C49F", "#FF6B6B", "#845EC2"]

#Le damos la figura correcta:
plt.figure(figsize=(6,6))

plt.pie(
    porcentajes,
    labels=ciudades,#Nombres en el gráfico
    autopct='%1.1f%%',#"Mostrame el porcentaje de cada porción". 
    explode=explode, #Separa una porción del gráfico 
    colors=colores
)

plt.title("Distribución de ingresos por ciudad")

#Imprimí en pantalla
plt.show()
