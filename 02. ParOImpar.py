# Saludo de cortesía al usuario:
print("\n¡Hola! Verificaremos número par o impar.\n")

# Se solicita número al usuario:
num1 = int(input("Ingrese un número: "))

# Estructura lógica para verificar número:
if num1 % 2 == 0:
    print(f"\nEl número '{num1}' es par.\n")
else:
    print(f"\nEl número '{num1}' es impar.\n")
