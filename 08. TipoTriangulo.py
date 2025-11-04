# Saludo de cortesía al usuario:
print("\n¡Hola! Determinaremos tipo de triángulo.\n")

# Se solicitan datos al usuario:
lado1 = float(input("Ingrese lado 1: "))
lado2 = float(input("Ingrese lado 2: "))
lado3 = float(input("Ingrese lado 3: "))

# Determinar tipo de triángulo:
if lado1 == 0 or lado2 == 0 or lado3 == 0:
    print("\n¡Error! Falta uno de los lados.\n")
elif (lado1 == lado2 and lado1 != lado3) or (lado2 == lado3 and lado2 != lado1) or (lado1 == lado3 and lado2 != lado3):
    print("\n¡El triángulo es: 'Isoscéles'!\n")
elif lado1 != lado2 and lado1 != lado3:
    print("\n¡El triángulo es: 'Escaleno'!\n")
else:
    print("\n¡El triángulo es: 'Equilátero'!\n")
