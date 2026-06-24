
def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar libro")
    print("2. Buscar libro")
    print("3. Eliminar libro")
    print("4. Actualizar disponibilidad")
    print("5. Mostrar libros")
    print("6. Salir")
    print("====================================")

def leer_opcion():
    try:
        opcion = int(input("Seleccione una opción: "))
        return opcion
    except ValueError:
        return -1

def validar_titulo(titulo):
    return titulo.strip() != ""

def validar_copias(copias):
    return copias >= 0

def validar_prestamo(prestamo):
    return prestamo > 0

def agregar_libro(lista_libros):
    print("\n--- AGREGAR LIBRO ---")
    titulo = input("Ingrese el título del libro: ")
    
    try:
        copias = int(input("Ingrese la cantidad de copias disponibles: "))
        prestamo = int(input("Ingrese el periodo de préstamo (en días): "))
    except ValueError:
        print("Error: Las copias y el periodo de préstamo deben ser números enteros.")
        return
    valido = True
    if not validar_titulo(titulo):
        print("Error: El nombre no puede estar vacío ni ser solo espacios en blanco.")
        valido = False
    if not validar_copias(copias):
        print("Error: Las copias deben ser un número entero mayor o igual que cero.")
        valido = False
    if not validar_prestamo(prestamo):
        print("Error: El período de préstamo debe ser un número entero mayor que cero.")
        valido = False

    if valido:
       
        nuevo_libro = {
            "titulo": titulo.strip(),
            "copias": copias,
            "prestamo": prestamo,
            "disponible": False
        }
        lista_libros.append(nuevo_libro)
        print(f"Libro '{titulo}' agregado exitosamente.")
    else:
        print("No se pudo registrar el libro debido a errores en los datos.")

def buscar_libro(lista_libros, titulo_buscar):
    for i in range(len(lista_libros)):
        if lista_libros[i]["titulo"].lower() == titulo_buscar.strip().lower():
            return i
    return -1

def eliminar_libro(lista_libros):
    print("\n--- ELIMINAR LIBRO ---")
    titulo_eliminar = input("Ingrese el título del libro que desea eliminar: ")
    posicion = buscar_libro(lista_libros, titulo_eliminar)
    
    if posicion != -1:
        libro_eliminado = lista_libros.pop(posicion)
        print(f"El libro '{libro_eliminado['titulo']}' ha sido eliminado correctamente.")
    else:
        print(f"El libro '{titulo_eliminar}' no se encuentra registrado.")

def actualizar_disponibilidad(lista_libros):
    for libro in lista_libros:
        if libro["copias"] >= 1:
            libro["disponible"] = True
        else:
            libro["disponible"] = False

def mostrar_libros(lista_libros):
    print("\n=== LISTA DE LIBROS ===")
    if not lista_libros:
        print("No hay libros registrados en el sistema.")
        return
        

    actualizar_disponibilidad(lista_libros)
    
    for libro in lista_libros:
        estado = "DISPONIBLE" if libro["disponible"] else "SIN COPIAS"
        print(f"Título: {libro['titulo']}")
        print(f"Copias: {libro['copias']}")
        print(f"Préstamo: {libro['prestamo']}")
        print(f"Estado: {estado}")
        print("****************************************")

def main():
    lista_libros = []
    
    while True:
        mostrar_menu()
        opcion = leer_opcion()
        
        if opcion == 1:
            agregar_libro(lista_libros)
        elif opcion == 2:
            print("\n--- BUSCAR LIBRO ---")
            titulo_buscar = input("Ingrese el título del libro a buscar: ")
            posicion = buscar_libro(lista_libros, titulo_buscar)
            if posicion != -1:
                libro = lista_libros[posicion]
                estado = "DISPONIBLE" if libro["copias"] >= 1 else "SIN COPIAS"
                print(f"\nLibro encontrado en la posición {posicion}:")
                print(f"Título: {libro['titulo']}")
                print(f"Copias: {libro['copias']}")
                print(f"Préstamo: {libro['prestamo']} días")
                print(f"Estado: {estado}")
            else:
                print("Mensaje de no encontrado.")
        elif opcion == 3:
            eliminar_libro(lista_libros)
        elif opcion == 4:
            actualizar_disponibilidad(lista_libros)
            print("\nDisponibilidad de todos los libros actualizada correctamente.")
        elif opcion == 5:
            mostrar_libros(lista_libros)
        elif opcion == 6:
            print('\n"Gracias por usar el sistema. Vuelva Pronto"')
            break
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()