#Controla TODO
import db
import categorias
import ciudades

# 1- Creamos la base de datos
db.crear_base()

# 2- Ejecutamos análisis
categorias.analizar_categorias()
ciudades.analizar_ciudades()



