#Convertidor de tempetura
celsius = float(input("Ingrese la temperatura en °C: "))
print("A que unidad desea convertir:")
print("1. Fahrenheit")
print("2. Kelvin")
opcion = int(input("Escribe tu opción: "))
match opcion:
    case 1:
        resultado = celsius * 9/5 + 32
        unidad = "°F"
    case 2:
        resultado = celsius + 273.15
        unidad = "K"
    case _:
        resultado = None
        print("Opción inválida")
if resultado is not None:
    print(celsius, "°C equivale a", resultado, unidad)