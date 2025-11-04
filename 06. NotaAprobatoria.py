# Saludo de cortesía al usuario:
print("\n¡Hola! Validaremos tu nota.\n")

# Se solicita nota al usuario:
nota = float(input("Ingrese su nota: "))

# Validar nota:
if nota > 10: 
    print("\n¡Error! Nota fuera de rango.\n")
elif nota >= 6 and nota <= 10:
    print("\n¡Has aprobado! Muy bien. :)\n")
else:
    print("\n¡Has reprobado! Qué mal. :(\n")
