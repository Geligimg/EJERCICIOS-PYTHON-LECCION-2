# 6. Operadores en acción
# • Objetivo: practicar + - * / // % ** y +=.
# • Consigna: con dos enteros a y b imprime todas esas operaciones.
# • Referencia: tabla de operadores (pág. 10).

a = int(input("Introduce un valor para a: "))
b = int(input("Introduce un valor para b: "))

suma = a + b
resta = a - b
multiplicación = a * b
división = a / b
división_entera = a // b
modulo = a % b
potencia = a ** b
asignación_a = a  
a += b  

print(f"El resultado de la suma es:", {suma})
print(f"El resultado de la resta es:", {resta})
print(f"El resultado de la multiplicación es:", {multiplicación})
print(f"El resultado de la división es:", {división})
print(f"El resultado de la división entera es:", {división_entera})
print(f"El resultado del módulo es:", {modulo})
print(f"El resultado de la potencia es:", {potencia})
print(f"El valor original de a era {asignación_a} y después de a += b es {a}")
