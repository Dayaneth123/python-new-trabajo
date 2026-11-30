# Programacion orientada en objetos (POO - OOP)
# Defini una clase ( molde para crear mas objetos de ese mismo tipo)
# (Vehiculos) con caracteristicas similares

class Vehiculo:
    #Atributos o bariavle (vehiculo)
    #Caracteristicas del vehiculo
    color = "Rojo"
    marca = "Ferrari"
    modelo = "Aventador"
    velocidad = 300
    caballaje = 500
    plazas = 2

    # Metodos son acciones que hacen el obeto (vehiculo) o (funcion)
    def setColor(self, color):
        self.color = color

    def getColor(self):
        return self.color

    def setModelo(self, modelo):
        self.modelo = modelo

    def getModelo(self):
        return self.modelo    

    def acelerar(self):       # ✅ Dentro de la clase
        self.velocidad += 1

    def frenar(self):         # ✅ Dentro de la clase
        self.velocidad -= 1

    def getVelocidad(self):   # ✅ Dentro de la clase
        return self.velocidad

# Fin definicion de clases

# Crear objetos / Instanciar la clase
vehiculo = Vehiculo()

print("VEHICULO 1")
vehiculo.setColor("Amarillo")
vehiculo.setModelo("Murcielago")

print(vehiculo.marca, vehiculo.getModelo(), vehiculo.getColor())
print("velocidad actual: ", vehiculo.getVelocidad())

vehiculo.acelerar()
vehiculo.acelerar()
vehiculo.acelerar()
vehiculo.acelerar()
vehiculo.frenar()
print("velocidad nueva: ", vehiculo.getVelocidad())

print("------------------------------")
#crear mas objetos
vehiculo2 = Vehiculo()

vehiculo2.setColor("Verde")
vehiculo2.setModelo("Gallardo")

print("VEHICULO 2: ")

print(vehiculo2.marca, vehiculo2.getModelo(), vehiculo2.getColor())
