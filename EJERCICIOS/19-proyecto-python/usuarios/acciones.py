import usuarios.usuario as modelo
import notas.acciones

class Acciones:
      def registro(self):
            print("\nOK!! Vamos a registrarte en el sistema .....")


            nombre = input("¿Cual es tu nombre?: ")
            apellidos = input("¿Cuales son tus apellidos?: ")
            email = input("¿Introduse tu email?: ")
            password = input("Digita tu contraseña: ")

            usuario = modelo.Usuario(nombre, apellidos, email, password)
            redistro = usuario.registar()

            if redistro[0] >= 1:
                  print(f"\nPerfecto {redistro[1].nombre} te has registrado con el email {redistro[1].email}")
            else:
                  print(f"\nNo te has registardo correctamente!!")

      def login(self):

            print("\nVale!! Identificate en el sistema...")

            try:

                email = input("¿Introduse tu email?: ")
                password = input("Digita tu contraseña: ")


                usuario = modelo.Usuario('', '', email, password)
                login = usuario.identifucar()

                if email == login[3]:
                  print(f"\nBienvenido@ {login[1]}, ha ingresado correctamente en el sistema el {login[5]}")
                  self.proximasAcciones(login)

            except Exception as e:
                  print(f"Login incorrecto: {e}")

      def proximasAcciones(self, usuarios):
            print("""
            Acciones disponibles:
            -Crear notas (crear)
            -Mostrar tus notas (mostrar)
            -Eliminar nota (eliminar)
            -Salir (salir)
            """)

            accion = input("¿Que qieres hacer?: ")
            hazEl = notas.acciones.Acciones()

            if accion == "crear":
                  hazEl.crear(usuarios)
                  self.proximasAcciones(usuarios)
            elif accion == "mostrar":
                  hazEl.mostrar(usuarios)
                  self.proximasAcciones(usuarios)
            elif accion == "eliminar":
                  hazEl.eliminar(usuarios)
                  self.proximasAcciones(usuarios)
            elif accion == "salir":
                  print(f"OK {usuarios[1]}, hasta pronto!!!...")
                  exit()
                  
                  
                  return None
            