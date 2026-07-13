nombre = str(input("Ingrese su nombre: "))
apellido = str(input("Ingrese su apellido: "))  
mail = str(input("Ingrese su correo electrónico: "))
edad = int(input("Ingrese su edad: "))

if nombre != "" and apellido != "" and mail != "" and edad > 18:
    print("Datos válidos.")
else:
    print("Error!".upper())


