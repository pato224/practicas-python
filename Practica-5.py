#El contador es una variable que se incrementa de 1 en 1

# cont = 0

# cont = cont + 1 #Ahora cont vale 1
# cont = cont + 1
# cont = cont + 1
# cont = cont + 1
# cont = cont + 1
# cont = cont + 1
# cont = cont + 1
# cont = cont + 1 #Ahora cont vale 8

# #Alternativa 

# cont ++ 1 #de esta manera cont acumula cada vez que se le suma 1, es decir, cont vale 9

# #Para este ejercicio necesitamos un software que ayude a registrar y calcular información Para este ejercicio necesitamos un software que ayude a registrar y calcular información financiera básica para nuestros y nuestras clientes.

# Tu tarea para esta semana es la siguiente:

# Registrar los ingresos mensuales de un cliente durante 6 meses usando un bucle while para solicitar el ingreso de cada mes. Validar que los ingresos sean números positivos. Si se ingresa un valor negativo, mostrá un mensaje indicando que el valor no es válido y volvé a pedir el dato.

# Calcular el total acumulado durante los 6 meses y el promedio mensual. Mostrá este resultado al final del programa.
# Inicializamos variables

suma_total = 0
mes = 1
cantidad_meses = 6

while mes <= cantidad_meses:
    # Solicitamos el ingreso del mes actual
    ingreso = input(f"Ingrese el ingreso del mes {mes}: ")
    ingreso = float(ingreso) # Usamos float por si hay decimales (centavos)

    if ingreso < 0:
        print("El valor no es válido, por favor ingrese un número positivo.")
        # No sumamos ni pasamos de mes, el bucle vuelve a pedir el dato
    else:
        suma_total += ingreso
        mes += 1 # Recién aquí pasamos al siguiente mes

# Cálculos finales
promedio = suma_total / cantidad_meses

print("-" * 30)
print(f"Total acumulado en 6 meses: ${suma_total}")
print(f"Promedio mensual: ${promedio}")