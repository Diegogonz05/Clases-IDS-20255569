DUI = input('')

largo = len(DUI) == 10
noveno = DUI.find("-") == 8
ultimo_caracter = (DUI[-1:])
elverdadero = int(ultimo_caracter)

esono = type(elverdadero) is int

print(esono and noveno and largo)