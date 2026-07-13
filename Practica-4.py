# numero = int(input("Ingrese un número: "))

# if numero > 0:
#     print("El numero ingresado es positivo")
# elif numero == 0:
#     print("El numero ingresado es cero")
# else:
#     print("El numero ingresado es negativo")

#Ejercicio 2

# nota = int(input("Ingrese su nota: "))

# if nota >= 9 and nota <= 10:
#     print("Excelente")
# elif nota >= 7 and nota < 9:
#     print("Muy bien")
# elif nota >= 4 and nota < 7:
#     print("Suficiente")
# elif nota >= 0 and nota < 4:
#     print("Insuficiente")
# else:
#     print ("Error! Nota no válida".upper())

#Ejercicio 3

# ingreso = int(input("Ingrese un numero del 1 al 4: "))

#ALTERNATIVA 1
# if ingreso == 1:
#     print("Uno")
# elif ingreso == 2:
#     print("Dos")
# elif ingreso == 3:
#     print("Tres")
# elif ingreso == 4:
#     print("Cuatro")
# else:
#     print("Error! Número no válido".upper()) 


#ALTERNATIVA 2
# match ingreso:
#     case 1:
#         print("Uno")
#     case 2:
#         print("Dos")
#     case 3:
#         print("Tres")
#     case 4:
#         print("Cuatro") 
#     case _: #Cierra el ciclo o toma los valores que no se han contemplado en los casos anteriores
#         print("Error! Número no válido".upper())


#Concatenaciones y funcion len()
# nombre = "Maria"
# apellido = "Gonzalez"

# nombre_completo = nombre + " " + apellido
#                                 #len() es una función que devuelve la longitud de una cadena de texto
# print("longitud de la cadena:", str(len(nombre_completo)), "Caracteres")

#Ejercicio 4

# nombre  = str(input("Ingrese su nombre: "))
# edad = input("Ingrese su edad: ")

# print ("Hola, "+ nombre + " Tenes " + edad + " Años")
# print (f"Hola, {nombre} tenes {edad} años de edad") #f es una forma de formatear cadenas de texto, permite insertar variables dentro de la cadena utilizando llaves {} y el nombre de la variable dentro de las llaves.

nombre = str(input("Ingrese su nombre: "))
apellido = str(input("Ingrese su apellido: "))
mail = str(input("Ingrese su correo electrónico: ")) 

# 2. Usamos find() sobre la variable 'mail' que ya tiene el texto del usuario
# Si find devuelve -1, significa que NO hay un "@"
if mail.count("@") == -1:
    print("Atención: El correo ingresado no parece válido (falta el @).")
else:
    print("Mail ingresado con éxito.") #find() es una función que devuelve la posición de la primera aparición de un substring en una cadena de texto, en este caso se busca el símbolo "@" para validar que el correo electrónico ingresado sea válido.
edad = int(input("Ingrese su edad: "))

if edad <= "18":
    print (f"Hola, {nombre.title()} {apellido.title()} tenes {edad} años de edad y tu correo electronico es {mail.lower()}") #title() es una función que convierte la primera letra de cada palabra en mayúscula y el resto en minúscula, mientras que lower() convierte toda la cadena de texto a minúscula.")
else :
    print("sos menor wachin, raja de aca")