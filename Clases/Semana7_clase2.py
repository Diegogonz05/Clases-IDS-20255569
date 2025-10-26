#Monto mayir a 100, 75 y menor o igual a 75

Monto = float(input())

Tipo = input("Tipo de monto (local/internacional)")

impuesto = 0

if Tipo.lower() == "local":
    if Monto > 100:
        impuesto = 0.07
        #print(f"{(impuesto * Monto):.2f}")
    elif Monto > 75:
        impuesto = 0.05
        #print(f"{(impuesto * Monto):.2f}")
    else:
        impuesto = 0
        #print(f"{(impuesto * Monto):.2f}")
elif Tipo.lower() == "internacional":
    if Monto > 100:
        impuesto = 0.12
        #print(f"{(impuesto * Monto):.2f}")
    elif Monto > 75:
        impuesto = 0.09
        #print(f"{(impuesto * Monto):.2f}")
    else:
        impuesto = 0
        #print(f"{(impuesto * Monto):.2f}")
else:
    print("No se escribió correctamente el tipo!")
    
print(f"{(impuesto * Monto):.2f}")