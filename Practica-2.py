nombre = "pedro"

ocupacion = "estudiante"

print(nombre,"es",ocupacion) #imprime el nombre y la ocupacion de la persona

ocupacion = "Carpintero"
                        #/n es salto de linea
print ("Nombre:", nombre, "\n y su ocupación es:", ocupacion) #imprime el nombre y la nueva ocupacion de la persona

#Los datos que se ingresan a los input son siempre Strings, aunque se pueden convertir a otros tipos de datos con funciones como int() o float().

Apellido = input("Ingrese su apellido: ") #solicita al usuario que ingrese su apellido

print("Nombre completo:", nombre, Apellido) #imprime el nombre y el apellido de la persona

""" print(type(nombre)) #imprime el tipo de dato de la variable nombre """

num1 = int(input("Ingrese un número: ")) #solicita al usuario que ingrese un número y lo convierte a entero
num2 = 10 

suma = num1 + num2 #suma el número ingresado por el usuario con el número 10
print("La suma de", num1, "y", num2, "es:", suma) #imprime la suma de los dos números