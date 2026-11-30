"""
Diccionarios: es un tipo de dato que alamcena un conjunto de datos.
En formato clave ---valor 
Es paresido a un array asociativo o un objeto json
"""

persona = {
    "nombre": "Carlos",
    "apellido": "Paz",
    "correo": "carlospaz@gmail.com"
}
#print(persona["correo"])

#Lista de diccionarios 

contactos = [
    {
        'nombre': 'Juna',
        'email': 'juan@gmail.com'
    },
    {
        'nombre': 'Carlos',
        'email': 'carlos@gmail.com'
    },
    {
        'nombre': 'Pedro',
        'email': 'pedro@gmail.com'
    }
]
contactos[0]['nombre'] = "Juancito"
print(contactos[0]['nombre'])

print("\nLista de contactos: ")
print("-------------------------------")

for contacto in contactos:
    print(f"Nombre del contacto: {contacto['nombre']}")
    print(f"Email del contacto: {contacto['email']}")
    print("------------------------------------")