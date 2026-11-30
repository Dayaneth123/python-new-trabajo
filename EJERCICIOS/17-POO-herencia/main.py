import clases

persona = clases.Persona()
persona.setNombre("Carlos")
persona.setApellido("Perez")
persona.setAltura("170 cm")
persona.setEdad("40 años")


print(f"La persona es: {persona.getNombre()} {persona.getApellido()}")
print(persona.hablar())

print("-------------------------------------------")


informatico = clases.Informatico()
informatico.setNombre("Juan")
informatico.setApellido("Garcia")

print(f"El informatico es: {informatico.getNombre()} {informatico.getApellido()}")
print(informatico.getLenguajes())
print(informatico.caminar())
print(informatico.experiencia)
print("-------------------------------------------")

tecnico = clases.TecticoRedes()
tecnico.setNombre("Raul")
print(tecnico.auditorRedes, tecnico.getNombre(), tecnico.getLenguajes())

print("------------------------------------")