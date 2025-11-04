# Saludo de cortesía al usuario:
print("\n¡Hola! Determinaremos año bisiesto.\n")

# Se solicita año al usuario:
anio = int(input("Ingrese un año: "))

# Estructura lógica para determinar año:
if (anio % 4 == 0 and anio % 100 != 0) or (anio % 4 == 0 and anio % 400 == 0):
    print(f"\n¡El año {anio} es bisiesto!\n")
else:
    print(f"\n¡El año {anio} no es bisiesto!\n")
