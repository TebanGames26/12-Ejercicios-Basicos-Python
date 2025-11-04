# Saludo de cortesía al usuario:
print("\n¡Hola! Determinaremos tipo de número.\n")

# Se solicita número al usuario:
num1 = int(input("Ingrese un número: "))

# Estructura lógica para determinar número:
if num1 > 0:
    print(f"\nEl número '{num1}', es positivo.\n")
elif num1 < 0:
    print(f"\nEl número '{num1}', es negativo.\n")
else:
    print(f"\n¡El número es cero!\n")
