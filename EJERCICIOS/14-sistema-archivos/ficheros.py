from io import open
import pathlib
import shutil

# Abrir archivo
ruta = str(pathlib.Path().absolute()) + "/fecheros_texto.txt"
archivo = open(ruta, "a+")

#Escribir en un archivo
archivo.write("*******Soy un texto metido desde python******\n")

#Cerrar archivo
archivo.close()

ruta = str(pathlib.Path().absolute()) + "/fecheros_texto.txt"
archivo_lectura = open(ruta, "r")

#Leer contenido
#contenido = archivo_lectura.read()

#print(contenido)

#Leer contenido y guardar en lista
lista = archivo_lectura.readlines()
archivo_lectura.close()

for frase in lista:
    print("- "+frase.upper())


#copiar archivo
"""
ruta_original = str(pathlib.Path().absolute()) + "/fecheros_texto.txt"
ruta_nueva = str(pathlib.Path().absolute()) + "/fecheros_copiado.txt"


shutil.copyfile(ruta_original, ruta_nueva)

#Mover un archivo 

ruta_original = str(pathlib.Path().absolute()) + "/fecheros_texto.txt"
ruta_nueva = str(pathlib.Path().absolute()) + "/fecheros_copiado_Nuevo.txt"


shutil.move(ruta_original,ruta_nueva)
"""

#eliminar

import os

ruta_nueva = str(pathlib.Path().absolute()) + "/fecheros_copiado_Nuevo.txt"
os.remove(ruta_nueva)
