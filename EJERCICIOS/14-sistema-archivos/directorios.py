import os 

#crear carpeta 
if not os.path.isdir("./mi_carpeta"):
    os.mkdir("./mi_carpeta")
else:
    print("Ya existe el directorio")

#eliminar carpeta
#os.rmdir('./mi_carpeta')

