#Asignacion de letras segun la calificacion final
nota = float(input("Ingrese la calificación final del estudiante (0-100): "))
if nota >= 90:
    letra = "A"
elif nota >= 80:
    letra = "B"
elif nota >= 70:
    letra = "C"
elif nota >= 60:
    letra = "D"
else:
    letra = "F"
print("La calificación final es:", nota)
print("La letra asignada es:", letra)