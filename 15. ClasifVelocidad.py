# Saludo de cortesía al usuario:
print("\n¡Hola! Clasificaremos velocidad.\n")

# Se solicita velocidad al usuario:
vel = float(input("Ingrese su velocidad (sin unidad): "))

# Estructura lógica para determinar velocidad:
if vel < 40:
    print("\n¡La velocidad representa: 'Lento'!\n")
elif vel >= 40 and vel <= 80:
    print("\n¡La velocidad representa: 'Normal'!\n")
elif vel >= 81 and vel <= 120:
    print("\n¡La velocidad representa: 'Rápido'!\n")
elif vel > 120:
    print("\n¡La velocidad representa: 'Muy Rápido'!\n")
