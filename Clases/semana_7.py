# FUNCIIONES DE LAS LISTAS
# lista.reverse() -- hace que los valores de la lista se den vuelta, es decir, el 0 con el ultimo, el 1 con el penultimo
# lista.remove() -- elimina el valor de una lista, dentro del parentesis va el valor , ej, 1
# lista.pop() -- elimina tambien, pero este regresa lo eliminado, por lo que se puede guardar en una var
# lista.insert(0, "") -- inserta algo a la lista, dentro del () va la posicion y lo que se quiere agregar
# lista.append() -- agrega algo a la lista al final

'''
lista = ["Ana", "Antonio", "Ana", "Jose", "Carlos"]

lista.append("Esteban")
print(lista)

lista.insert(int(input("numero de posicion:")), input("Pone el nuevo nombre"))

print(lista)
sustituir = int(input("Dame otro numero para sustituir"))

lista[sustituir] = input("Dame el nombre que quieres agregar: ")

print(lista)

lista.remove("Carlos")

print(lista)

#borrar un nombre, pero guardandolo en una variable

nombre_borrado = lista.pop(0)

print(nombre_borrado)
'''
##########################################################
#Herramientas de control de flujo --- if
'''
numero = 6

hola = int(input("dame un numero"))

if hola == numero:
    print("Acertaste! es 6")
else:
    print("jajajaaj q  pendejo fallaste")'''
    
nota = float(input("Dame tu nota"))

if nota > 8:
    print("Excelente")
elif nota > 6:
    print("Buena nota")
else:
    print("Muy malo")



