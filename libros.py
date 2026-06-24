def agregar_libro(lista_libros):
    """Registra un nuevo libro en el sistema validando su integridad."""
    print("\n--- INGRESO DE NUEVO LIBRO ---")
    titulo = input("Ingrese título: ").strip()
    if not titulo:
        print("⚠️ Título requerido.")
        return
    for libro in lista_libros:
        if libro["titulo"].lower() == titulo.lower():
            print("⚠️ El libro ya figura en inventario.")
            return
    autor = input("Autor: ").strip()
    if not autor:
        print("⚠️ Autor requerido.")
        return
    try:
        año = int(input("Año de publicación: "))
        if año < 1000 or año > 2025:
            print("⚠️ Año inválido o inconsistente.")
            return
    except ValueError:
        print("⚠️ Se esperaba un valor numérico entero.")
        return
    genero = input("Género: ").strip()
    nuevo_libro = {
        "titulo": titulo,
        "autor": autor,
        "año": año,
        "genero": genero if genero else "No especificado"
    }
    lista_libros.append(nuevo_libro)
    print("✅ Operación de inserción ejecutada con éxito.")


def buscar_libro_avanzado(lista_libros):
    """Busca en el inventario por coincidencia de Título O Autor."""
    if not lista_libros:
        print("\n📭 Repositorio inactivo o vacío.")
        return
    termino = input("\nBuscar (Título o Autor): ").strip().lower()
    if not termino:
        return
    encontrados = []
    for libro in lista_libros:
        if (termino in libro["titulo"].lower() or
                termino in libro["autor"].lower()):
            encontrados.append(libro)
    if encontrados:
        print(f"\n🔍 Exitoso. ({len(encontrados)} coincidentes)")
        for n, libro in enumerate(encontrados, 1):
            print(f" {n}. '{libro['titulo']}' por {libro['autor']} [{libro['año']}]")
    else:
        print("❌ Ningún registro coincide con el criterio.")


def mostrar_menu_libros():
    """Muestra las opciones disponibles para el usuario."""
    print("\n" + "=" * 40)
    print(" SISTEMA DE GESTIÓN DE LIBROS")
    print("=" * 40)
    print("1. Agregar libro")
    print("2. Buscar libro")
    print("3. Salir")
    print("=" * 40)


if __name__ == "__main__":
    lista_libros = []
    while True:
        mostrar_menu_libros()
        opcion = input("Seleccione una opción [1-3]: ").strip()
        if opcion == "1":
            agregar_libro(lista_libros)
        elif opcion == "2":
            buscar_libro_avanzado(lista_libros)
        elif opcion == "3":
            print("\n👋 Cerrando el sistema de libros. Hasta pronto.")
            break
        else:
            print("⚠️ Opción inválida. Seleccione 1, 2 o 3.")