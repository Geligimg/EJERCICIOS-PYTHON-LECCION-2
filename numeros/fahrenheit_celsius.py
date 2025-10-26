#  Escribir un programa que convierta un valor dado en grados Fahrenheit a grados Celsius

fahrenheit = float(input("Introduce la temperatura en Fahrenheit: "))


celsius = (5 / 9) * (fahrenheit - 32)

print(f"{fahrenheit}°F son {celsius:.2f}°C")
