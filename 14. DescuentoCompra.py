# Saludo de cortesía al usuario:
print("\n¡Hola! Calcularemos tu descuento.\n")

# Se solicita monto al usuario:
compra = float(input("Ingrese valor de su compra: "))

# Estructura lógica para determinar descuento:
if compra > 100 and compra < 200:
    calc1 = compra * 0.10
    desc1 = compra - calc1
    print(f"\n¡Tienes descuento del 10%! Pagas: ${desc1}\n")
elif compra > 200:
    calc2 = compra * 0.20
    desc2 = compra - calc2
    print(f"\n¡Tienes descuento del 20%! Pagas: ${desc2}\n")
else:
    print("\n¡Lo sentimos! No aplica descuento.\n")
