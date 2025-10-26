#Ejercicios de chat gpt
'''
palabra = input()
numero = int(input())

print(f"{palabra[:numero]}{palabra[-numero:]}")
'''
######
'''
numero = [0,0,0,0,0]
numero[0] = int(input())
numero[1] = int(input())
numero[2] = int(input())
numero[3] = int(input())
numero[4] = int(input())

cuales = int(input())


print(f"{sum(numero[0:cuales])}")'''

### correos, debe tener 4 antes y 4 despues del @

# died@gonz
'''
correo = input()

tiene_4 = correo.find('@') > 3 
despues = len(correo) - (correo.find('@') + 1) >= 4
print(despues)
'''

#lapiz mochila - palali python
'''
palabra = input()

print(f"{palabra[:3]}{palabra[:2:-1]}")


mitad = len(palabra) // 2
print(f"{palabra[:mitad]}{palabra[:mitad:-1]}")'''
'''
#hola@gmail.com
correo = input()
#1
tiene_arroba = correo.count("@") == 1
#2
antes_y_despues_3 = (correo.find("@") + 1) >= 4 and len(correo) - (correo.find("@") + 1) >= 3

arroba = correo.find("@") 
partedespuesdelarroba= correo[arroba + 1:]
#3
tienepuntodespues = partedespuesdelarroba.find(".") >= 1

#4
espacios = correo.count(" ") == 0

#5
inicia_punto = correo[:1] != "." and correo[-1] != "."

#6

dos_puntos = ".." not in correo

#7

termina_dominio = correo[-4:] == ".com" or correo[-4:] == ".org" or correo[-4:] == ".edu" or correo[-3:] == ".sv"

print(tiene_arroba and antes_y_despues_3 and tienepuntodespues and espacios and inicia_punto and dos_puntos and termina_dominio)
'''

#slicing step

variable = float(input())


esono = variable == int(variable)

print(esono)