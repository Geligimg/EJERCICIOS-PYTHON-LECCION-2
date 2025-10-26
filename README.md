# Índice y explicación de los ejercicios de la Lección 2: Tipos Simples en Python

 Aquí explico de forma sencilla cómo he resuelto cada ejercicio del apartado 2.1 de la lección 2 de Python, de un pdf qeu habia y de la presentación. He intentado escribirlo de la manera más clara posible, contando mi razonamiento y los pasos que seguí en cada caso.

---

## Estructura del repositorio

Para organizarme mejor, he creado una carpeta principal llamada `apartado2.1` y dentro he puesto subcarpetas según el tipo de dato: una para números, otra para cadenas y otra para booleanos. Así me resulta más fácil encontrar cada ejercicio y tenerlo todo ordenado.

apartado2.1/
├── numeros/
├── cadenas/
├── booleanos/

---

## Ejercicios de números

### v1.0-ejercicio1: Sumadora mínima (`numeros/sumadora_minima.py`)

En este ejercicio tenía que pedir dos números y mostrar la suma. Primero probé sumando como cadenas y vi que no salía bien, así que usé int() para convertirlos y sumarlos correctamente.

```python
# v1.0-ejercicio1
num1 = input("Introduce el primer número: ")
num2 = input("Introduce el segundo número: ")
num1 = int(num1)
num2 = int(num2)
suma_numeros = num1 + num2
print("El resultado como numeros es:", suma_numeros)
```

### v1.0-ejercicio2: Operadores en acción (`numeros/operadores_en_accion.py`)

Aquí practiqué todos los operadores básicos con dos números. Fui probando cada uno y mostrando el resultado para entender bien cómo funciona cada operación.

```python
# v1.0-ejercicio2
```

### v1.0-ejercicio6: Edad correcta (`numeros/edad_correcta.py`)

Aquí tenía que pedir el año de nacimiento y calcular la edad actual. Usé int() para convertir el año y resté al año actual.

### v1.0-ejercicio6

año_nacimiento = input("Introduce tu año de nacimiento")
año_nacimiento = int(año_nacimiento)
edad = (2025 - año_nacimiento)
print("Tienes actualmente", edad, "años")

```

---

## Ejercicios de booleanos
### v1.0-ejercicio7: Captura el error (`booleanos/captura_error.py`)
Me pidieron repetir el cálculo de la edad pero usando try/except para capturar si el usuario no ponía un número. Así el programa no se rompe y muestra un mensaje claro.

```python
# v1.0-ejercicio7
try:
    año_nacimiento = int(input("Introduce tu año de nacimiento: "))
    edad = 2025 - año_nacimiento
    print(f"Tienes {edad} años.")
except ValueError:
```

---

## Ejercicios de cadenas

### v1.0-ejercicio8: Tu primer input (`cadenas/primer_input.py`)

Aquí simplemente pedí el nombre al usuario y lo saludé usando print.

```python
# v1.0-ejercicio8
nombre = input("Escribe tu nombre:")
print(f"Hola,,{nombre}")
```

### v1.0-ejercicio9: Mi primera f-string (`cadenas/primer_fstring.py`)

Me pidieron usar f-strings para mostrar nombre y edad, y también formatear un número decimal. Probé la alineación de decimales y vi cómo se ajusta el formato.

```python
# v1.0-ejercicio9
nombre = input("Escribe tu nombre")
numero = float(input("Escribe un número decimal"))
print(f"{nombre} tiene {edad} años.")
print(f"El número formateado es: {numero:6.3f}")
```

### v1.0-ejercicio10: Cambiar guiones bajos por espacios y poner en mayúscula inicial (`cadenas/nombre_espacios.py`)

Me pidieron transformar una cadena con guiones bajos en una frase con espacios y cada palabra con la inicial en mayúscula. Usé replace para cambiar los guiones por espacios y luego title para poner las mayúsculas.

```python
# v1.0-ejercicio10
cadena = "juan_perez_garcia"
resultado = cadena.replace("_", " ").title()
print(resultado) 
```

### v1.0-ejercicio11: Longitud de una palabra (`cadenas/longitud_palabra.py`)

Pedí una palabra o frase y usé len() para contar los caracteres. Así el usuario puede probar con cualquier texto.

```python
# v1.0-ejercicio11
palabra = input("Introduce una palabra o frase:")
longitud = len(palabra)
print(f"La palabra '{palabra}' tiene {longitud} letras.")

### v1.0-ejercicio12: Limpia y formatea (`cadenas/limpia_formatea.py`)
Aquí practiqué strip, lower y upper. Pedí una frase con espacios y mostré cómo se ve original, sin espacios, en minúsculas y en mayúsculas.

```python
# v1.0-ejercicio12
frase = input("Introduce una frase con espacios al inicio y final")
print(f"Original: '{frase}")
print(f"Sin espacios: '{frase.strip()}'")
print(f"En minúsculas: '{frase.lower()}'")
print(f"En mayúsculas: '{frase.upper()}'")
```

### v1.0-ejercicio13: Hola, variable (`cadenas/hola_variable.py`)

Declaré una variable con un nombre y la mostré en pantalla. Probé a cambiar el valor y vi que el mensaje cambiaba también.

```python
# v1.0-ejercicio13
persona = "Pepe"
print(f"Hola {persona}")
```

### v1.0-ejercicio14: Hola Python en mayúsculas y con guiones (`cadenas/hola_python.py`)

Transformé una cadena fija a mayúsculas y cambié los espacios por guiones usando upper y replace.

```python
# v1.0-ejercicio14
cadena = "hola mundo desde python"
resultado = cadena.upper().replace(" ", "-")
print(resultado) 
```

### v1.0-ejercicio15: Caracteres Unicode (`cadenas/caracteres_unicode.py`)

Probé a imprimir emojis usando sus códigos Unicode con la función chr(). Me pareció curioso ver cómo se muestran distintos símbolos.

```python
# v1.0-ejercicio15
emoji1 = chr(0x1F984)  
emoji2 = chr(0x1F680)  
emoji3 = chr(0x1F31F) 

print(f"Emoji 1: {emoji1} (Unicornio)")
print(f"Emoji 2: {emoji2} (Cohete)")
print(f"Emoji 3: {emoji3} (Estrella brillante)")
```

---

## Control de versiones

Para cada ejercicio he hecho al menos dos commits: uno al empezar y otro al terminar. También he puesto etiquetas para marcar la versión final de cada uno, por ejemplo `v1.0-ejercicio1`. Así puedo volver atrás si lo necesito y tengo todo bien documentado
---
