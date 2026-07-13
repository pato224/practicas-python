inventario = []

# Bucle principal del programa
while True:
    
    print("SISTEMA DE GESTIÓN DE PRODUCTOS")
    print("1. Agregar producto")
    print("2. Visualizar productos")
    print("3. Buscar producto por nombre")
    print("4. Eliminar producto por posición")
    print("5. Salir")
    
    opcion = input("Seleccione una opción (1-5): ").strip()
    
    # OPCIÓN 1: AGREGAR PRODUCTO

    if opcion == "1":
        print("\n--- Registrar Nuevo Producto ---")
        
        # Validación del nombre (que no esté vacío)
        while True:
            nombre = input("Nombre del producto: ").strip()
            if nombre:
                break
            print("Error: El nombre no puede estar vacío.")
            
        # Validación de la categoría (que no esté vacía)
        while True:
            categoria = input("Categoría: ").strip()
            if categoria:
                break
            print("Error: La categoría no puede estar vacía.")
            
        # Validación del precio (Solo numero entero positivo)
        while True:
            precio_str = input("Precio (en pesos, sin centavos): ").strip()
            if precio_str.isdigit():  # Verifica que sean solo dígitos
                precio = int(precio_str)
                if precio >= 0:
                    break
            print("Error: Ingrese un precio válido (número entero positivo).")
            
        # Crea la sublista y la agrega a la lista principal
        nuevo_producto = [nombre, categoria, precio]
        inventario.append(nuevo_producto)
        print(f"¡Producto '{nombre}' registrado con éxito!")
        
    # OPCIÓN 2: VISUALIZAR PRODUCTOS

    elif opcion == "2":
        print("Productos Registrados")
        if not inventario:
            print("No hay productos registrados en el sistema.")
        else:
            # Recorre un for usando enumerate para tener el número de orden
            for indice, producto in enumerate(inventario, start=1):
                # Desempaquetamos la sublista
                nom, cat, pre = producto
                print(f"{indice}. Nombre: {nom} | Categoría: {cat} | Precio: ${pre}")
                
    # OPCIÓN 3: BÚSQUEDA DE PRODUCTOS

    elif opcion == "3":
        print("Buscar Producto")
        if not inventario:
            print("El inventario está vacío. No hay nada que buscar.")
        else:
            busqueda = input("Ingrese el nombre del producto a buscar: ").strip().lower()
            if not busqueda:
                print("Error: No ingresó ningún término de búsqueda.")
            else:
                coincidencias = False
                # Recorremos la lista para buscar coincidencias
                for producto in inventario:
                    if busqueda in producto[0].lower():
                        print(f"-> Encontrado: Nombre: {producto[0]} | Categoría: {producto[1]} | Precio: ${producto[2]}")
                        coincidencias = True
                
                if not coincidencias:
                    print("No se encontraron resultados para la búsqueda.")
                    
    # OPCIÓN 4: ELIMINACIÓN DE PRODUCTOS

    elif opcion == "4":
        print("Eliminar Producto")
        if not inventario:
            print("No hay productos para eliminar.")
        else:
            # Muestra de productos
            print("Productos disponibles:")
            for indice, producto in enumerate(inventario, start=1):
                print(f"  [{indice}] - {producto[0]}")
                
            posicion_str = input("\nIngrese el número del producto que desea eliminar: ").strip()
            
            if posicion_str.isdigit():
                posicion = int(posicion_str)
                # Valida que el número corresponda a un índice de la lista
                if 1 <= posicion <= len(inventario):
                    # Eliminamos usando pop() ajustando el índice
                    producto_eliminado = inventario.pop(posicion - 1)
                    print(f"¡El producto '{producto_eliminado[0]}' fue eliminado correctamente!")
                else:
                    print("Error: El número de posición no existe en la lista.")
            else:
                print("Error: Debe ingresar un número entero válido.")
                
    # OPCIÓN 5: SALIR

    elif opcion == "5":
        print("Gracias por utilizar el sistema. ¡Hasta luego!")
        break  # Rompe el bucle while y finaliza el programa
        

    # VALIDACIÓN DE OPCIÓN INCORRECTA DEL MENÚ

    else:
        print("Opción no válida. Por favor, seleccione un número del 1 al 5.")