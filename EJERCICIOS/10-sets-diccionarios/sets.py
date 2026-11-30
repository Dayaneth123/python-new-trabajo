"""
SET es un tipo de dato, para tener una coleccion de valores, pero no tiene ni indice ni orden
"""
personas = {
    "Carlos",
    "Sandra",
    "Pedro",
    "Juan"
}
personas.add("Valeria")
personas.remove("Sandra")

print(type(personas))
print(personas)