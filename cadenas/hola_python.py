# 1. Dada la cadena fija "hola mundo desde python", imprime la misma cadena en mayúsculas y con todos los espacios reemplazados por guiones (-).
# Debes hacerlo sin condicionales y usando únicamente métodos de cadena como upper() y replace().

# Salida esperada: HOLA-MUNDO-DESDE-PYTHON

cadena = "hola mundo desde python"
resultado = cadena.upper().replace(" ", "-")
print(resultado) 
