
correo = input("")

tiene_un_arroba = correo.count("@") == 1

adondeesta_arroba = correo.find("@")  

cantidad_antes_y_despues = (adondeesta_arroba + 1) >= 4 and (len(correo) - (adondeesta_arroba + 1) ) > 3

punto = correo.count(".") >= 1

espacios = " " not in correo

inicia_termina = correo[0] != "." and correo[-1] != "."
print(tiene_un_arroba and cantidad_antes_y_despues and punto and espacios and inicia_termina)