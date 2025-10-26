#tupplas

tupla1 = ("Hamburguesa", "Pizza", "Tacos", "Pupusas", "Hotdog")
tupla2 = ("Papas fritas", "Alitas de pollo", "Ensalada", "Sopa", "Lasaña")

plato = int(input())
complemento = int(input())

print(f"El pedido de Alvin es: {tupla1[plato - 1]} con {tupla2[complemento - 1]}")

