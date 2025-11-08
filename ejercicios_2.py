# 1. Contar cuántos caracteres tiene la frase (incluyendo espacios)
frase = "Hola mundo"
print(len("Hola mundo"))
# 2. Convertir el nombre a mayúsculas
nombre = "juan perez"
print(nombre.upper())
# 3. Contar cuántas veces aparece la letra "a" en el texto
texto = "La casa esta vacía"
print(texto.count("a"))
# 4. Mostrar la palabra repetida 5 veces, separada por espacios
palabra = "Python"
print([palabra]*5)
# 5. Mostrar la última letra de la cadena
mensaje = "Programación"
print(mensaje[11])
# 6. Mostrar la cadena al revés
cadena = "Hola Mundo"
print((cadena)[::-1])
# 7. Reemplazar "Java" por "Python" en la frase
frase = "Me gusta Java"
frase = "Me gusta Java"
frase = frase.replace("Java", "Python")
print(frase)
# 8. Mostrar solo los primeros 4 caracteres del título
titulo = "Introducción"
titulo =f"{titulo[0:1]}{titulo[1:2]}{titulo[2:3]}{titulo[3:4]}"
print( titulo)
# 9. Contar cuántas palabras tiene la oración (separadas por espacios)
oracion = "Python es divertido"
oracion = "Python es divertido"
cantidad_palabras = len(oracion.split())
print(cantidad_palabras)
# 10. Convertir la cadena a formato título → "El Señor De Los Anillos" libro = "el señor de los anillos"
libro = "el señor de los anillos"
libro_titulo = libro.title()
print(libro_titulo)
# 11. Quitar los espacios en blanco al inicio y al final del saludo
saludo = "   Hola mundo   "
saludo = "   Hola mundo   "
saludo_limpio = saludo.strip()
print(saludo_limpio)
# 12. Verificar si la cadena contiene solo letras (sin números ni símbolos)
codigo = "Python3"
solo_letras = codigo.isalpha()
print(solo_letras)