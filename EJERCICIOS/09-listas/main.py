""""
listas arrays son colesiones o conjuntos de datos/valores, bajo un unico nombre.
para acceder a esos valores usar un inico numerico.
"""
#Definir la lista
peliculas = ["Batman", "Spiderman", "El señor de los anillos"]
"""
print(peliculas)

cantantes = list(('Maelo', 'Marck', 'Jennifer Lopez'))

print(cantantes)

years = list(range(2024,2050))
print(years)

variada = ["Victor", 30, 4.4, True, "Texto"]
print(variada)

#indices
peliculas[1] = "La gran estafa"
print(peliculas[1])
print(peliculas[-2])
print(peliculas[1:3])
print(peliculas[0:2])
print(peliculas[1:])

#añadir elementos a una lista

peliculas.append("el hobbit")
print(peliculas)

#Recorres una lista 

nueva_pelicula = ""
while nueva_pelicula != "parar":
    nueva_pelicula = input("Introduce la nueva pelicula: ")

    if nueva_pelicula != "parar":
        peliculas.append(nueva_pelicula)
print("\n********Estado de Peliculas*********")

for pelicula in peliculas:
    print(f"{peliculas.index(pelicula)}. {pelicula}")
"""
#listas multidimencionales
print("\n******Liata de contactos ********")
contactos =[
    [
        'carlos',
        'carlos@gmail.com'
    ],
    [
        'Luis',
        'luis@gmail.com'
    ],
    [
        'Sandra',
        'sandra@gmail.com'
    ]
]
for contasto in contactos:
   for elemento in contasto:
      if contasto.index(elemento) == 0:
         print("Nombre: " + elemento)
      else:
         print("Email: " + elemento)
   print("\n")




#print(contactos[1][1])
