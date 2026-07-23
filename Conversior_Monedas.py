#Convertir pesos mexicanos a diferentes tipos de monedas
cantidad = float(input("Ingrese la cantidad en pesos mexicanos (MXN): "))
print("Seleccione la moneda a la que desea convertir:")
print("1. Dólar estadounidense (USD)")
print("2. Euro (EUR)")
print("3. Baht tailandés (THB)")
print("4. Yen japonés (JPY)")
print("5. Won surcoreano (KRW)")
print("6. Dólar australiano (AUD)")
print("7. Sol peruano (PEN)")
print("8. Dólar canadiense (CAD)")
print("9. Bolívar venezolano (VES)")
print("10. Peso argentino (ARS)")
opcion = int(input("Escriba su opción: "))
match opcion:
    case 1:
        resultado = cantidad / 16.5
        moneda = "USD"
    case 2:
        resultado = cantidad / 18.0
        moneda = "EUR"
    case 3:
        resultado = cantidad / 0.45
        moneda = "THB"
    case 4:
        resultado = cantidad / 0.12
        moneda = "JPY"
    case 5:
        resultado = cantidad / 0.013
        moneda = "KRW"
    case 6:
        resultado = cantidad / 11.5
        moneda = "AUD"
    case 7:
        resultado = cantidad / 2.8
        moneda = "PEN"
    case 8:
        resultado = cantidad / 8.2
        moneda = "CAD"
    case 9:
        resultado = cantidad / 0.0023
        moneda = "VES"
    case 10:
        resultado = cantidad / 0.0046
        moneda = "ARS"
    case _:
        print("Opción inválida")
        resultado = None
print("La cantidad de", cantidad, "MXN equivale a", resultado, moneda)