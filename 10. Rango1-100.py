# Saludo de cortesía al usuario:
print("\n¡Hola! Verificaremos rango de número (1 - 100).\n")

# Se solicita ingresar número al usuario:
num1 = int(input("Ingrese un número: "))

# Estructura para determinar rango:
if num1 >= 1 and num1 <= 100:
    print(f"\nEl número '{num1}', está en el rango.\n")
else:
    print(f"\nEl número '{num1}', NO está en el rango.\n")
