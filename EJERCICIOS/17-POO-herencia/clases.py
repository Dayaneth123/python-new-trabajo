# Herencia: es la posibilidad de compartir atributos y metodos
# entre clases. y que diferentes clases heredan de otros

class Persona: 

    def getNombre(self):
        return self.nombre

    def getApellido(self):
        return self.apellidos

    def getAltura(self):
        return self.altura 

    def getEdad(self):
        return self.edad 

    def setNombre(self, nombre):
        self.nombre = nombre

    def setApellido(self, apellidos):
        self.apellidos = apellidos
    
    def setAltura(self, altura):
        self.altura = altura

    def setEdad(self, edad):
        self.edad = edad

    def hablar(self):
        return "Estoy Hablando"

    def caminar(self):
        return "Estoy caminando"

    def dormir(self):
        return "Estoy durmiedo"

class Informatico(Persona):

    def __init__(self):
        self.lenguajes = "HTML, CSS, JavaScrip, PHP"
        self.experiencia = 5 


    def getLenguajes(self):
        return self.lenguajes 

    def apernder(self, lenguajes):
        self.lenguajes = lenguajes
        return self.lenguajes

    def programar(self):
        return "Estoy programando"

    def repararPC(self):
        return "He reparado tu PC"


class TecticoRedes(Informatico):

    def __init__(self):
        super().__init__()
        self.auditorRedes = "experto"
        self.experienciaRedes = 15


    def auditoria(self):
        return "Estoy auditando una red"
    
    