#Queremos entender cómo se distribuen las ventas según la ciudad para tomar mejores decisiones comerciales.

 #Preguntas claves: 1-¿Qué ciudad genera más ingresos? || 2-¿Cuánto vende cada ciudad? || 3-¿Qué porcentaje del total representa cada ciudad?
 
 #-------------------------------------------------------------------------------------------------------------------------------------------
 
#1- ¿Qué ciudad genera más ingresos?

import pandas as pd

datos = [
    ["Laptop","Tech",1000,2,"Buenos Aires"],
    ["Mouse","Tech",20,10,"Córdoba"],
    ["Teclado","Tech",50,5,"Rosario"],
    ["Silla","Hogar",150,3,"Mendoza"],
    ["Escritorio","Hogar",300,1,"Buenos Aires"],
]

df = pd.DataFrame(datos,columns=["Producto","Categoria","Precio","Cantidad","Ciudad"])

df["Ingresos"] = df["Precio"] * df["Cantidad"]

idx = df["Ingresos"].idxmax()

ciudad_top = df.loc[idx, "Ciudad"]
ingresos_top = df.loc[idx, "Ingresos"]

#print("La ciudad con mayor ingresos es: ", ciudad_top," con un ingreso de: ", ingresos_top)

#-------------------------------------------------------------------------------------------------------------------------------------------

#2- ¿Cuánto vende cada ciudad?

ingre_por_ciudad = df.groupby("Ciudad")["Ingresos"].sum()

#print(ingre_por_ciudad)

#-------------------------------------------------------------------------------------------------------------------------------------------

#3- ¿Qué porcentaje del total representa cada ciudad?

porcentaje_ciudades = ingre_por_ciudad / df["Ingresos"].sum() * 100

print(porcentaje_ciudades)