#Crea y carga datos.

import sqlite3

def crear_base():
    conexion = sqlite3.connect("Data Analyst/data/ventas.db")
    cursor = conexion.cursor()
    
    cursor.execute("DROP TABLE IF EXISTS ventas")
    
    cursor.execute ("""
    CREATE TABLE ventas(
        producto TEXT,
        categoria TEXT,
        precio INTEGER,
        cantidad INTEGER,
        ciudad TEXT
    )
    """)
    
    cursor.execute("""
    INSERT INTO ventas VALUES
    ('Laptop','Tech',1000,2,'Buenos Aires'),
    ('Mouse','Tech',20,10,'Córdoba'),
    ('Teclado','Tech',50,5,'Rosario'),
    ('Silla','Hogar',150,3,'Mendoza'),
    ('Escritorio','Hogar',300,1,'Buenos Aires')               
    """)
    
    conexion.commit()
    conexion.close()