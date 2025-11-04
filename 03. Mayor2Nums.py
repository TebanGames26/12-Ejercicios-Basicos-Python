# Saludo de cortesía al usuario:
print("\n¡Hola! Determinaremos número mayor, menor o igual.\n")

# Se solicitan números al usuario:
num1 = int(input("Ingrese primer número: "))
num2 = int(input("Ingrese segundo número: "))

# Determinar número mayor y menor:}
if num1 > num2:
    print(f"\n¡El {num1} es mayor que {num2}!\n")
elif num2 > num1:
    print(f"\n¡El {num2} es mayor que {num1}!\n")
else:
    print("\n¡Los números son iguales!\n")
