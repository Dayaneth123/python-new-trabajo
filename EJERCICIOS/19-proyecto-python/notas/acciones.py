import notas.nota as modelo

class Acciones:
    def crear(self, usuarios):
        print(f"\nOK {usuarios[1]} !!Vamos a crear una nota....")

        titulo = input("Introduce el titulo de la nota: ")
        descipcion = input("Digite el contenido de la nota: ")

        nota = modelo.Nota(usuarios[0], titulo, descipcion)
        guardar = nota.guardar()

        if guardar[0] >= 1:
            print(f"\nPerfecto has guardado la nota: {nota.titulo}")
        else:
            print(f"\nNo se a guardado la nota, lo siento {usuarios[1]}")

    def mostrar(self, usuarios):
        print(f"\nVale {usuarios[1]}!! Aqui tienes tu nota:")

        nota = modelo.Nota(usuarios[0])
        notas = nota.listar()

        for nota in notas:
                print("\n*************************")
                print(nota[2])
                print(nota[3])
                print("\n*******************************************")

    def eliminar(self, usuarios):
        print(f"\nOK {usuarios[1]}!! Vamos a borrar la nota")

        titulo = input("Introduce el titulo de la nota a borrar: ") 
        nota = modelo.Nota(usuarios[0], titulo)
        eliminar = nota.eliminar()

        if eliminar[0] >= 1:
                 print(f"Hemos borrado la nota: {nota.titulo}")
        else:
                 print("No se ha borrado la nota")         

         

