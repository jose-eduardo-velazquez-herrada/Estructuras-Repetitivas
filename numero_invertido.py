numero = input("Ingresa un número entero: ")

invertido = ""
for digito in numero[::-1]:
    invertido += digito

print("El número invertido es:", int(invertido))
