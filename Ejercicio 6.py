clientes = [
    "cliente 1: Ana", 
    "cliente 2: ", 
    "cliente 3: María", 
    "cliente 4: Carlos", 
    "cliente 5: "
]

for cliente in clientes:
    partes = cliente.split(":") 
    nombre_cliente = partes[1].strip() 
    
    if not nombre_cliente:
        print(f"Alerta: {partes[0]} tiene el nombre vacío.")
    else:   
        print(f"Nombre del cliente: {nombre_cliente}")