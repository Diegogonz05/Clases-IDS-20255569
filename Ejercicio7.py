#C3

nombre = input().lower()

apellido = input().lower()

nick = nombre[:5] + apellido[0]
pin = (len(nombre) * 1000 + len(apellido)) % 10000

ID = "C3-" + nick + "-" + str(pin)

print(f"Nick: {nick}")
print(F"Pin: {pin}")
print(f"ID: {ID}")