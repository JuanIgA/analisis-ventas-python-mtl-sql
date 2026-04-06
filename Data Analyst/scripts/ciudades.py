#Analiza ciudades

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

def analizar_ciudades():

    # 1- SQL → filtra y agrupa (obtiene datos)
    # 2- PANDAS → calcula y analiza (transforma y calcula)
    # 3- Matplotlib → le dá imágen (comunica datos)

    #Crear conexión
    conexion = sqlite3.connect("Data Analyst/data/ventas.db")

    #-----------------------------------------------------------------------------------------------------------------------------

    #Ingresos por ciudad:

    df = pd.read_sql_query("""
    SELECT ciudad, SUM(precio * cantidad) AS Ingresos
    FROM ventas
    GROUP BY ciudad
    """, conexion)

    print(df)

    #-----------------------------------------------------------------------------------------------------------------------------

    #Porcentaje en Pandas:

    df["Porcentaje"] = df["Ingresos"] / df["Ingresos"].sum() * 100

    print("\nIngresos por Ciudad:")
    print(df)

    #-----------------------------------------------------------------------------------------------------------------------------

    #Graficamos:

    plt.figure(figsize=(6,6))

    plt.pie( #Para barras: plt.bar(df["Porcentaje",df["Ciudad"])
        df["Porcentaje"],
        labels=df["ciudad"],
        autopct='%1.1f%%',
        startangle=90
    )

    plt.axis('equal') 
    plt.title("Distribución porcentual de ingresos por ciudad: ")
    plt.savefig("Data Analyst/outputs/ciudades.png")
    plt.close()

    #Cerrar conexión
    conexion.close()