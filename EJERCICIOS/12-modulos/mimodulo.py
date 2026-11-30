def holaMundo(nombre):
    return f"Hola como estas, {nombre}"

def suma():
    numero = int(input('Digite un numero: '))
    while numero != 0:
        lista = list(str(numero))
        sumas = [int(num)for num in lista]
        print(sum(sumas))
        numero = int(input('Digite un numero:' ))
suma()
