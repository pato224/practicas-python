# Creamos un diccionario con información de una cliente
cliente = {
"nombre": "Lucía",
"edad": 30,
"ciudad": "Córdoba"
}
# Usamos get() para acceder a una clave existente y a una que no existe
print(cliente.get("nombre")) # Salida: Lucía
print(cliente.get("telefono")) # Salida: None
# Usamos keys() para ver todas las claves del diccionario
print(cliente.keys())
# Salida: dict_keys(['nombre', 'edad', 'ciudad'])
# Usamos values() para ver todos los valores
print(cliente.values())
# Salida: dict_values(['Lucía', 30, 'Córdoba'])
# Usamos items() para ver los pares clave-valor
print(cliente.items())
# Salida: dict_items([('nombre', 'Lucía'), ('edad', 30), ('ciudad','Córdoba')])
# Agregamos una nueva clave con setdefault()
cliente.setdefault("telefono", "123-4567")
print(cliente)
# Salida: {'nombre': 'Lucía', 'edad': 30, 'ciudad': 'Córdoba','telefono': '123-4567'}
# Eliminamos una clave con pop()
cliente.pop("edad")
print(cliente)
# Salida: {'nombre': 'Lucía', 'ciudad': 'Córdoba', 'telefono':'123-4567'}