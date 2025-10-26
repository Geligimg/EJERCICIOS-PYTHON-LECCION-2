# 4. Captura el error
# • Objetivo: try/except básicos.
# • Consigna: repite el ejercicio anterior; si el usuario no escribe un número, muestra “Introduce
# un año válido”.
# • Referencia: excepciones y try/except 
try:
    año_nacimiento = int(input("Introduce tu año de nacimiento: "))
    edad = 2025 - año_nacimiento
    print(f"Tienes {edad} años.")
except ValueError:
    print("Introduce un año válido.")
