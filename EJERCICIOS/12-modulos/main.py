"""
Modulos: son funcionalidades ya hechas para reutilizar.

En paython hay muchos modulos, los los podemos consultar aqui:


#Importa modulo como propio

#import mimodulo
#from mimodulo import holaMundo

#print(mimodulo.holaMundo("Carlos ADSO"))
#print(mimodulo.suma)

#print(holaMundo("Carlos ADSO"))

import datetime

print(datetime.date.today())

fecha_completa = datetime.datetime.now()

print(fecha_completa)
print(fecha_completa.year)
print(fecha_completa.month)
print(fecha_completa.day)

fecha_personalizada = fecha_completa.strftime("%d/%m/%Y, %H:%M:&S")
print("Mi fecha personalizada es: ", fecha_personalizada)

print(datetime.datetime.now().timestamp())

# Modulo de Matematicas
import math

print("Raiz cuadarada de 10: ",math.sqrt(10))

print("Numero pi: ", math.pi)

print("Redondear: ", math.floor(6.854875))
"""
# Modulo random 

import random

print("Numero aleatorio entre 15 y 67: ", random.randint(15,67))