#Analiza categorías

import pandas as pd
import sqlite3 
import matplotlib.pyplot as plt

def analizar_categorias():
    
    # 1- SQL → filtra y agrupa (obtiene datos)
    # 2- PANDAS → calcula y analiza (transforma y calcula)
    # 3- Matplotlib → le dá imágen (comunica datos)

    #Creamos la conexión:
    conexion = sqlite3.connect("Data Analyst/data/ventas.db")

    #-----------------------------------------------------------------------------------------------------------------------------

    # 1- ¿Cuánto fueron los ingresos?

    df_total = pd.read_sql_query("""
    SELECT SUM(precio*cantidad) AS total
    FROM ventas
    """, conexion)

    print (f"Los ingresos fueron de ${df_total.loc[0,'total']}")

    #-----------------------------------------------------------------------------------------------------------------------------

    #¿Qué producto generó más ingresos?

    df_producto = pd.read_sql_query("""
    SELECT producto, SUM(precio * cantidad) AS Ingresos
    FROM ventas
    GROUP BY producto
    ORDER BY Ingresos DESC
    """, conexion)

    producto_top = df_producto.loc[0, "producto"]

    ingreso_top = df_producto.loc[0, "Ingresos"]

    print(f"El producto que generó mayores ingresos fue {producto_top}, con un ingreso de ${ingreso_top}")


    #-----------------------------------------------------------------------------------------------------------------------------

    # 2- ¿Qué categoría genera más ingresos?

    df = pd.read_sql_query("""
    SELECT categoria, SUM(precio * cantidad) AS Ingresos
    FROM ventas
    GROUP BY categoria
    ORDER BY Ingresos DESC
    """, conexion)

    print("La categoría con mayor ingreso fue: ", df.loc[0, 'categoria'])

    #-----------------------------------------------------------------------------------------------------------------------------

    # 3- ¿Qué porcentaje del total representa cada categoría?

    df["porcentaje"] = df['Ingresos'] / df_total.loc[0,"total"] * 100

    # Gráfico para categorías
    plt.figure(figsize=(8,5))

    plt.bar(df["categoria"], df["porcentaje"])

    plt.title("Distribución porcentual de ingresos por categoría")
    plt.xlabel("Categoría")
    plt.ylabel("Porcentaje (%)")

    plt.savefig("Data Analyst/outputs/categorias.png")
    plt.close()

    # Gráfico porcentual para productos
    plt.figure(figsize=(8,5))

    df_producto["porcentaje"] = df_producto["Ingresos"] / df_total.loc[0,"total"] * 100

    plt.pie( 
        df_producto["porcentaje"],
        labels=df_producto["producto"],
        autopct='%1.1f%%',
        startangle=90
    )

    plt.title("Distribución porcentual de ingresos por producto")

    plt.savefig("Data Analyst/outputs/productos.png")
    plt.close()

    # Exportar a CSV
    df.to_csv("ingresos_por_categoria.csv", index=False)
    df_producto.to_csv("ingresos_por_producto.csv", index=False)

    #Cerrar conexión
    conexion.close()


