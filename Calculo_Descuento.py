#Calcular precio final con descuento
precio = float(input("Ingrese el precio original del producto: "))
if precio <= 100:
    descuento = 0
elif precio <= 200:
    descuento = 0.10
elif precio <= 500:
    descuento = 0.20
else:
    descuento = 0.25
precio_final = precio - (precio * descuento)
print("El precio final con descuento es de: $", precio_final, ".00")