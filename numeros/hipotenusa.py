# 1. Calcular la hipotenusa de un triángulo rectángulo.

a = float(input("Introduce el valor del cateto 'a': "))
b = float(input("Introduce el valor del cateto 'b': "))


hipotenusa = (a**2 + b**2) ** 0.5

print(f"La hipotenusa es: {hipotenusa:.2f}")
