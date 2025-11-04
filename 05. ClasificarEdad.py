# Saludo de cortesía al usuario:
print("\n¡Hola! Clasificaremos tu edad.\n")

# Se solicita edad al usuario:
edad = int(input("Ingrese su edad: "))

# Clasificar edad del usuario:
if edad >= 0 and edad <= 2:
    print("\n¡Eres un bebé!\n")
elif edad >= 3 and edad <= 12:
    print("\n¡Eres un niño!\n")
elif edad >= 13 and edad <= 17:
    print("\n¡Eres un adolescente!\n")
elif edad >= 18 and edad <= 59:
    print("\n¡Eres un adulto!\n")
else:
    print("\n¡Eres un adulto mayor!\n")
