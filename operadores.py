#=================================================================
#Operadores en Python
print("=============OPERADORES ARITMETICOS================")
a = 10
b = 5
print(f"la suma de a mas b es igual:",a + b)
print(f"la resta de a menos b es igual a:", a-b)
print(f"la multiplicación de a por b es igual a:", a*b)
print(f"la divisió de a y b es igual a:", a/b)
print("============OPERADORES RELACIONALES=================")
print("a == b", a==b)#el simbolo == es para comparar relaciones identicas
print("a!=b",a!=b) #el signo de admiracion significa diferente
print("a<b",a<b)#relacion menor que
print("a>b",a>b)#relacion mayor que
print(" a <=b",a<=b)#relaciones menoles o iguales
print("a>=b",a>=b)#para relaciones mayores o iguales
print("==========OPERADORES LOGICOS=========")
x= True
y= False
#AND
print("x and y",x and y)
print("x or y",x or y)
print("x o y",x is not y)
print("==========OPERADONES UNARIOS=========")
z=7
print("z es positivo",{+z})# esta estructura sirve para desigmar valores positivos
print("z es negativo",{-z})# sirve para designar valores negativos
print("not(z>0)",{not(z>0)})
print("not(z>0)",{not(-z>0)})