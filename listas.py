nombres = ["alicia", "ruben", "roberto", "pedro", "sol"]

# print(nombres[0]) #imprime alicia, porque es el primer elemento de la lista
# print(nombres[-1]) #imprime sol, porque es el último elemento de la lista

# indice = 0
# while indice < len(nombres):
#     print(nombres[indice])
#     indice = indice + 1

i = 0  

while i < len(nombres):
    print(nombres[i])
    i = i + 1 #Es lo mismo que i += 1, es decir, el contador se incrementa de 1 en 1

print("Ahora con el for")

for i in range (0,len(nombres),1):
    print(nombres[i])

print("Ahora con el for in")

for i in range (0, len(nombres),1):
    print(nombres[i])

for nombre in nombres: #Forma automatica de recorres toda la lista, sin necesidad de usar un contador
    print(nombre)

