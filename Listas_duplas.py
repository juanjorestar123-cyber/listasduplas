#LISTAS EN PYTHON
#Las listas son datos que tienen como caracteristicas ser mutables
#las listas son ordenadas
#las listas se definen con llaves
#Ejwmplo
estudiantes= ["ERIK","ZULETA","NATALIA","JUAN","LEONARDO"]
print(estudiantes)# imprimir la lista
print(len(estudiantes))#imprimir la cantidad de datos
print(estudiantes[2]) #imprimir la posicion de la lista
estudiantes[2]="LORENA" #modificar o mutar una lista
print(estudiantes)#imprimir nuevamente
estudiantes.append("JEAN")#append sirve para agregar un objeto a la lista
print(estudiantes)#imprimir lista
estudiantes.remove("ERIK")#remove sirve para eliminar un objeto de la lista
print(estudiantes)#imprimir lista
del estudiantes[3]#del sirve para eliminar una posicion diferente
print(estudiantes)#imprime lista
print("mostrar todas las frutas")
for estudiantes in estudiantes:
 print("-",estudiantes)
 #===================================================================
 #==================================TUPLAS====================
 #LAS TUPLAS SON ORDENADAS
 #las tuplas no son mutables 
 #las tuplas se definen con()
 equipos =("nacional","millonarios","santafe","junior","emerica","tolima")
 print(equipos)#imprime la tupla
 print(" el equipos es",equipos[3])#muestra la posicion
