# Saludo de cortesía al usuario:
print("\n¡Hola! Determinaremos tu signo zodiacal.\n")

# Se definen variables necesarias:
signo = ['Aries', 'Tauro', 'Géminis', 'Cáncer', 'Leo', 'Virgo', 
        'Libra', 'Escorpio', 'Sagitario', 'Capricornio', 'Acuario', 'Piscis']

# Se pide al usuario que ingrese su día y mes de nacimiento:
dia = int(input("Introduce el día de tu nacimiento: "))
mes = int(input("Introduce el mes de tu nacimiento (en número, 1-12): "))

# Según el día y el mes, se determina el signo zodiacal:
# (Se recorren las condiciones de cada signo)
if (mes == 3 and dia >= 21) or (mes == 4 and dia <= 19):
    resultado = signo[0]  # Aries
elif (mes == 4 and dia >= 20) or (mes == 5 and dia <= 20):
    resultado = signo[1]  # Tauro
elif (mes == 5 and dia >= 21) or (mes == 6 and dia <= 20):
    resultado = signo[2]  # Géminis
elif (mes == 6 and dia >= 21) or (mes == 7 and dia <= 22):
    resultado = signo[3]  # Cáncer
elif (mes == 7 and dia >= 23) or (mes == 8 and dia <= 22):
    resultado = signo[4]  # Leo
elif (mes == 8 and dia >= 23) or (mes == 9 and dia <= 22):
    resultado = signo[5]  # Virgo
elif (mes == 9 and dia >= 23) or (mes == 10 and dia <= 22):
    resultado = signo[6]  # Libra
elif (mes == 10 and dia >= 23) or (mes == 11 and dia <= 21):
    resultado = signo[7]  # Escorpio
elif (mes == 11 and dia >= 22) or (mes == 12 and dia <= 21):
    resultado = signo[8]  # Sagitario
elif (mes == 12 and dia >= 22) or (mes == 1 and dia <= 19):
    resultado = signo[9]  # Capricornio
elif (mes == 1 and dia >= 20) or (mes == 2 and dia <= 18):
    resultado = signo[10]  # Acuario
elif (mes == 2 and dia >= 19) or (mes == 3 and dia <= 20):
    resultado = signo[11]  # Piscis
else:
    resultado = "Fecha inválida"

# Se muestra el resultado al usuario:
print(f"\nTu signo zodiacal es: {resultado}\n")
