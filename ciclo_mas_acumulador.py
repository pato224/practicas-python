#hacer un programa en el que el usuario ingrese numeros enteros indefinidamente, y finalice la carga al ingresar el valor cero (0). al concluir el programa debera mostrar la suma total de los numeros ingresados

suma = 0
numero = input("ingrese un numero positivo, o ingrese 0 para finalizar: ")
numero = int(numero)
while numero != 0:
    suma = suma + numero
    numero = input("ingrese un numero positivo, o ingrese 0 para finalizar: ")
    numero = int(numero)
print(f"La suma total de los numeros ingresados es: {suma}")
