lista = [0,0,0,0,0,0]

lista[0] = float(input(''))
lista[1] = float(input(''))
lista[2] = float(input(''))
lista[3] = float(input(''))
lista[4] = float(input(''))
lista[5] = float(input(''))

print(f"Maximo: {max(lista):.2f}")
print(f"Minimo: {min(lista):.2f}")
print(f"Diferencia: {(max(lista) - min(lista)):.2f}")
print(f"Suma: {sum(lista):.2f}")
print(f"Promedio: {(sum(lista)/6):.2f}")

