# Lista donde se guardan los animales
animales = []

while True:
    print("=== MENÚ ===")
    print("1. Crear un nuevo animal")
    print("2. Listar todos los animales")
    print("3. Borrar un animal por ID (posición)")
    print("4. Borrar un animal por nombre")
    print("5. Borrar todos los animales")
    print("6. Listar un animal por ID (posición)")
    print("7. Salir")

    opcion = input("Seleccione una opción: ")

    # Crear un nuevo animal
    if opcion == "1":
        nombre = input("Ingrese el nombre del animal: ")
        animales.append(nombre)
        print("Animal agregado correctamente.\n")

    # Listar animales
    elif opcion == "2":
        if len(animales) == 0:
            print("No hay animales registrados.\n")
        else:
            print("Lista de animales:")
            for i in range(len(animales)):
                print(f"ID {i} → {animales[i]}")
            print("")

    #Borrar un animal por ID (posición)
    elif opcion == "3":
        if len(animales) == 0:
            print("La lista está vacía.\n")
        else:
            try:
                id_borrar = int(input("Ingrese el ID del animal a borrar: "))
                if 0 <= id_borrar < len(animales):
                    eliminado = animales.pop(id_borrar)
                    print(f"Animal '{eliminado}' eliminado.\n")
                else:
                    print("ID fuera de rango.\n")
            except ValueError:
                print("Debe ingresar un número entero válido.\n")

    # OPCIÓN 4: Borrar un animal por nombre
    elif opcion == "4":
        if len(animales) == 0:
            print("La lista está vacía.\n")
        else:
            nombre = input("Ingrese el nombre del animal que quiere borrar: ")
            if nombre in animales:
                animales.remove(nombre)
                print(f"Animal '{nombre}' eliminado.\n")
            else:
                print("Ese animal no existe.\n")

    # OPCIÓN 5: Borrar todos los animales
    elif opcion == "5":
        animales.clear()
        print("Todos los animales han sido eliminados.\n")

    # OPCIÓN 6: Listar un animal por ID
    elif opcion == "6":
        if len(animales) == 0:
            print("La lista está vacía.\n")
        else:
            try:
                id_buscar = int(input("Ingrese el ID del animal: "))
                if 0 <= id_buscar < len(animales):
                    print(f"Animal con ID {id_buscar}: {animales[id_buscar]}\n")
                else:
                    print("ID fuera de rango.\n")
            except ValueError:
                print("Debe ingresar un número entero válido.\n")

    # OPCIÓN 7: Salir del programa
    elif opcion == "7":
        print("Saliendo del programa.")
        break

    # Opción inválida
    else:
        print("Opción inválida. Intente de nuevo.\n")
