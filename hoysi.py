'''
DUI = input("")

largo = len(DUI) == 10
noveno = DUI.find("-") == 8
ultimo_caracter = (DUI[-1:])
esono = type(ultimo_caracter) is int


print(esono and noveno and largo)
'''
'''
palabra = input("")
letra = input("")
contiene_letra = palabra.count(letra) >= 1
print(contiene_letra)
'''
'''
otra_palabra = input()
otra_letra = input()

contiene_letra = otra_letra in otra_palabra

print(contiene_letra)'''


DUI = input('')

largo = len(DUI) == 10
noveno = DUI.find("-") == 8
ultimo_caracter = (DUI[-1:])
elverdadero = int(ultimo_caracter)

esono = type(elverdadero) is int

print(esono and noveno and largo)