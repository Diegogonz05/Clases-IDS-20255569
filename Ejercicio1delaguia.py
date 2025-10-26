#Estudio
# Ejercicicios 

#primera condicion
correo = input("")

tiene_un_arroba = correo.count("@") == 1

#segunda condicion
adondeesta_arroba = correo.find("@")
cantidad_antes_y_despues = (adondeesta_arroba + 1) >= 4 and (len(correo) - (adondeesta_arroba + 1) ) > 3



#tercera condicion
punto = correo.count(".") >= 1


#cuarta condicion

espacios = " " not in correo

# quinta


inicia_termina = correo[0] != "." and correo[-1] != "."
print(tiene_un_arroba and cantidad_antes_y_despues and punto and espacios and inicia_termina)

