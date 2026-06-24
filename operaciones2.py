def mostrar_menu():
    """Imprime el menú principal en la consola."""
    print("\n" + "="*50)
    print(" SISTEMA DE GESTIÓN DE PELÍCULAS")
    print("="*50)
    print("1. Agregar película")
    print("2. Listar todas las películas")
    print("3. Buscar película")
    print("4. Actualizar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("="*50)

def agregar_pelicula(lista_peliculas):
    """Solicita datos al usuario y agrega un nuevo registro al inventario."""
    print("\n--- AGREGAR NUEVA PELÍCULA ---")
    nombre = input("Ingrese el nombre de la película: ").strip()
    if not nombre:
        print("⚠️ El nombre no puede estar vacío.")
        return
    for pelicula in lista_peliculas:
        if pelicula["nombre"].lower() == nombre.lower():
            print(f"⚠️ La película '{nombre}' ya se encuentra registrada.")
            return
    try:
        año = int(input("Ingrese el año de estreno: "))
        if año < 1888 or año > 2024:
            print("⚠️ Año fuera de rango válido (1888 - 2024).")
            return
    except ValueError:
        print("⚠️ Entrada inválida. Debe ser un número entero.")
        return
    categoria = input("Ingrese la categoría: ").strip()
    if not categoria:
        print("⚠️ La categoría no puede estar vacía.")
        return
    nueva_pelicula = {
        "nombre": nombre,
        "año": año,
        "categoria": categoria
    }
    lista_peliculas.append(nueva_pelicula)
    print(f"✅ Película '{nombre}' guardada exitosamente.")

def listar_peliculas(lista_peliculas):
    """Itera y muestra todas las películas registradas."""
    if not lista_peliculas:
        print("\n📭 La base de datos se encuentra vacía.")
        return
    print(f"\n--- INVENTARIO ({len(lista_peliculas)} registros) ---")
    for idx, pelicula in enumerate(lista_peliculas, start=1):
        print(f"{idx}. {pelicula['nombre'].title()} ({pelicula['año']}) - {pelicula['categoria'].capitalize()}")

def buscar_pelicula(lista_peliculas):
    """Busca coincidencias parciales o exactas por nombre."""
    if not lista_peliculas:
        print("\n📭 No hay películas registradas para buscar.")
        return
    termino = input("\nIngrese el término a buscar: ").strip().lower()
    if not termino:
        print("⚠️ El término de búsqueda no puede ser vacío.")
        return
    coincidencias = [p for p in lista_peliculas if termino in p["nombre"].lower()]
    if not coincidencias:
        print("❌ No se hallaron resultados.")
    else:
        print(f"\n🔍 Se hallaron {len(coincidencias)} resultado(s):")
        for idx, pelicula in enumerate(coincidencias, start=1):
            print(f" {idx}. {pelicula['nombre'].title()} ({pelicula['año']})")

def actualizar_pelicula(lista_peliculas):
    """Localiza un registro exacto por nombre y permite su modificación."""
    if not lista_peliculas:
        print("\n📭 Directorio vacío.")
        return
    nombre_buscado = input("\nPelícula exacta a modificar: ").strip().lower()
    indice_encontrado = -1
    # Búsqueda manual del índice
    for i, pelicula in enumerate(lista_peliculas):
        if pelicula["nombre"].lower() == nombre_buscado:
            indice_encontrado = i
            break
    if indice_encontrado == -1:
        print("❌ Película no localizada en los registros.")
        return
    ref_pelicula = lista_peliculas[indice_encontrado]
    print(f"\n📝 Modificando: {ref_pelicula['nombre'].title()}")
    print("Nota: Presione Enter sin escribir nada para mantener el valor actual.")
    nuevo_nombre = input(f"Nuevo nombre [{ref_pelicula['nombre']}]: ").strip()
    if nuevo_nombre:
        ref_pelicula["nombre"] = nuevo_nombre
    nuevo_año_str = input(f"Nuevo año [{ref_pelicula['año']}]: ").strip()
    if nuevo_año_str:
        try:
            nuevo_año = int(nuevo_año_str)
            ref_pelicula["año"] = nuevo_año
        except ValueError:
            print("⚠️ Año inválido ignorado. Se conservará el original.")
    nueva_categoria = input(f"Nueva categoría [{ref_pelicula['categoria']}]: ").strip()
    if nueva_categoria:
        ref_pelicula["categoria"] = nueva_categoria
    print("✅ Registro actualizado con éxito.")

def eliminar_pelicula(lista_peliculas):
    """Elimina de forma segura un registro tras confirmación del usuario."""
    if not lista_peliculas:
        print("\n📭 No hay datos para eliminar.")
        return
    nombre_eliminar = input("\nIngrese nombre exacto de película a eliminar: ").strip().lower()
    for i, pelicula in enumerate(lista_peliculas):
        if pelicula["nombre"].lower() == nombre_eliminar:
            print(f"\n🗑️ Se eliminará definitivamente: {pelicula['nombre'].title()}")
            confirmacion = input("¿Confirma la eliminación? (S/N): ").strip().lower()
            if confirmacion in ['s', 'si', 'y', 'yes']:
                del lista_peliculas[i]
                print("✅ Eliminación completada.")
            else:
                print("❌ Operación abortada.")
            return
    print("❌ No se encontró ninguna película con ese nombre exacto.")