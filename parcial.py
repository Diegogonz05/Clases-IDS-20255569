numero1 = int(input())
numero2 = int(input())

vof = numero1 == numero2

print(vof)

######
'''
num1 = int(input())
num2 = int(input())

multiplo = num1 / num2 is not float

print(multiplo)
'''
#####
'''
palabra = input()
letra = input()

termina = palabra[-1:] == letra

print(termina)
'''
#####
'''
palabrat = input(")

derechor = palabrat[::-1] == palabrat

print(derechor)
'''
#####
'''

otra_palabra = input()
otra_letra = input()

contiene_letra = otra_letra in otra_palabra

print(contiene_letra)
'''
########
'''
valor = input()

entero_o_no = valor is int

print(entero_o_no)

'''
DUI = input("")

largo = len(DUI) == 10
caracter = DUI.find("-") == 8
esentero = type(DUI[-1::]) is int

print(esentero and caracter and largo)
