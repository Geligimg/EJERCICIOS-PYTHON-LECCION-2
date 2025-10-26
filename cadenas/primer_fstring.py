# 9. Mi primera f-string
# • Objetivo: f-strings.
# • Consigna: con nombre y edad, imprime: Pepe tiene 20 años.
# • Extensión: muestra alineación de decimales :6.3f.
nombre = input("Escribe tu nombre")
edad = input("Escribe tu edad")
numero = float(input("Escribe un número decimal"))
print(f"{nombre} tiene {edad} años.")
print(f"El número formateado es: {numero:6.3f}")
