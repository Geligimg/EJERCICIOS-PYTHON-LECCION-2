# 2. Dada la cadena fija "juan_perez_garcia", imprime el nombre con espacios en lugar de guiones bajos y en Title Case (cada palabra con inicial mayúscula).
# Debes hacerlo sin condicionales y usando únicamente métodos de cadena como replace() y title(). (Opcional: si la cadena viniera en mayúsculas, puedes usar lower() antes de title().)

cadena = "juan_perez_garcia"
resultado = cadena.replace("_", " ").title()
print(resultado) 