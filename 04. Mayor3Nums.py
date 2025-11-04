# Saludo de cortesía al usuario:
print("\n¡Hola! Determinaremos número mayor, menor o igual.\n")

# Se solicitan números al usuario:
num1 = int(input("Ingrese primer número: "))
num2 = int(input("Ingrese segundo número: "))
num3 = int(input("Ingrese tercer número: "))

# Determinar número mayor y menor:
if num1 > num2 and num1 > num3:
    print(f"\n¡El número {num1} es el mayor!\n")
elif num2 > num1 and num2 > num3:
    print(f"\n¡El número {num2} es el mayor!\n")
elif num3 > num1 and num3 > num2:
    print(f"\n¡El número {num3} es el mayor!\n")
else:
    print("\n¡Los números son iguales!\n")
