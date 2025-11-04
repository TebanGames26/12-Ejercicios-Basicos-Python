# Saludo de cortesía al usuario:
print("\n¡Hola! Determinaremos temperatura.\n")

# Se solicita temperatura al usuario:
temp = float(input("Ingrese temperatura: "))

# Clasificación de temperatura:
if temp < 0:
    print("\nLa temperatura representa: 'Frío extremo.'\n")
elif temp >= 0 and temp <= 20:
    print("\nLa temperatura representa: 'Frío'.\n")
elif temp >= 21 and temp <= 30:
    print("\nLa temperatura representa: 'Templado'.\n")
else:
    print("\nLa temperatura representa: 'Calor'.\n")
