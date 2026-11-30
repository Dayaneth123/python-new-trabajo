cantantes = ['2pac', 'Drake', 'Bad Bunny', 'julio Iglesias']
numeros = [1, 2, 5, 8, 3, 4]

#ordenar una lista 
#print(numeros)
numeros.sort()
#print(numeros)

#Añadir elementos a la lista
cantantes.append("Don Omar")
cantantes.insert(1,"Tito Nieves")
#print(cantantes)


#eliminar elementos de la lista 
cantantes.pop(1)
cantantes.remove('Don Omar')
#print(cantantes)

#Dar la vuelta a una lista
#print(numeros)
numeros.reverse()
#print(numeros)


#Buscar dentro de una lista
#print('Drake'in cantantes)

#contar elementos de la lista
#print(cantantes)
#print(len(cantantes))

#cuantas veses aparese un elemento
numeros.append(8)
print(numeros.count(8))

#unir listas 
cantantes.extend(numeros)
print(cantantes)



