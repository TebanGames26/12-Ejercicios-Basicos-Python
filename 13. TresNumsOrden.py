# Saludo de cortesía al usuario:
print("\n¡Hola! Determinaremos orden de números.\n")

# Se solicitan números al usuario:
num1 = int(input("Ingrese primer número: "))
num2 = int(input("Ingrese segundo número: "))
num3 = int(input("Ingrese tercer número: "))

# Estructura lógica para determinar orden:
if num1 < num2 and num1 < num3:
    print("\n¡El orden es ascendente!\n")
elif num1 > num2 and num1 > num3:
    print("\n¡El orden es descendente!\n")
else:
    print("\n¡La lista está desordenada!\n")
