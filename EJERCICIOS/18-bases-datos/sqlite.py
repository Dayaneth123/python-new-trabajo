#Importar modelo

import sqlite3
#Conexion a base de datos 
conexion = sqlite3.connect('prueba.db')


#crear crusor
cursor = conexion.cursor()
#Crear tabala
cursor.execute("""
CREATE TABLE IF NOT EXISTS productos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo varchar(255), 
    descripcion text,
    precio int(255)           
);
""")

#Guardar el cambio
conexion.commit()

"""
#Insertar datos
cursor.execute("INSERT INTO productos VALUES(null, 'Segundo producto','Descripcion de mi producto', 800)")
conexion.commit()
"""

# Borrar registros
#cursor.execute("DELETE FROM productos")
#conexion.commit()

#Insertar muchos registros a la ves 
productos = [
    ("Portatil", "15 Pulgadas", 700000),
    ("Telefono Movil", "IPhone", 2500000),
    ("Procesador", "Core7", 900000),
    ("Tablet", "10 Pulgadas", 500000),
]
cursor.executemany("INSERT INTO productos VALUES (null,?,?,?)", productos)
conexion.commit()

#Actualizar up
cursor.execute("UPDATE productos SET precio=600000 WHERE precio=500000 ")

# Listar datos 
cursor.execute("SELECT * FROM productos WHERE precio <= 1000000;")
productos = cursor.fetchall()

for producto in productos:
    print("ID: ", producto[0])
    print("Titulo: ", producto[1])
    print("Descripcion:", producto[2])
    print("Precio: ", producto[3])
    print("\n")



#Cerrar la conexion
conexion.close()