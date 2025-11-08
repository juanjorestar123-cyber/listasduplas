
#La cade de caracteres se refiere a una serie de datos que ocupan un espacio de memoria
#Ejemplo A,1,?;JM= Y SI SE UNEN forman cadenas de caracteres
#::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
print("hola mundo")
print("Juan")
curso ="programacion uno"
print ("su curso es:",curso)
institucion = "SENA" # variable tipo texto
Universidad ="SENA"
trimestre = 1#variable tipo numero 
#imprimir varias variables
print("su curso es:",curso,"su instituciones es:", institucion, "su trimestre es:",trimestre)
print(len(institucion)) #el comando len sirve para contar los numeros de caracteres
print(len(curso))
#::::::::::::::::::::::::::::::::::::::::
print(curso.upper()) #el comando upper sirve para poner la cadena en MAYUSCULA
print(curso.lower()) #el comando lower sirve para poner la cadena en minusculas
#::::::::::::::::::::::::::::::::::::::::
print(institucion[0]) #los corchetes sirven para traer la posicion de la cadena
print(institucion[1])
print(institucion[2])
print(institucion[3])
#::::::::::::::::::::::::::::::::::::::::
print(institucion[0:4]) #LOS CORCHERES Y LOS DOS PUNTOS TRAE UN RANGO DE LA CADENA
#CONCATENAR
print((institucion + " " +curso).upper())
#COMPARAR UNA CADENA 
print(curso == institucion) #FALSO
print(institucion == Universidad)
print("Analisis y desarrollo de sistemas".replace("sistemas","software"))
#::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
nombre= "juan jose davila gil"
correo= f"{nombre[0:1]}{nombre[5:6]}{nombre[10:16]}{nombre[17]}@sena.edu.co".lower()
print("su correo es ",correo)