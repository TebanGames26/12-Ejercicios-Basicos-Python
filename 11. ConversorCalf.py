# Saludo de cortesía al usuario:
print(f"\n¡Hola! Clasificaremos nota.\n")

# Se solicita nota al usuario:
nota = float(input("Ingrese su nota: "))

# Estructura para determinar nota:
if nota >= 90 and nota <= 100:
    print(f"\n¡Su rango es: 'A'!\n")
elif nota >= 80 and nota <= 89:
    print(f"\n¡Su rango es: 'B'!\n")
elif nota >= 70 and nota <= 79:
    print(f"\n¡Su rango es: 'C'!\n")
elif nota >= 60 and nota <= 69:
    print(f"\n¡Su rango es: 'D'!\n")
elif nota < 60.0:
    print(f"\n¡Su rango es: 'F'!\n")
elif nota > 100:
    print(f"\n¡Error! La nota está fuera de rango.\n")
