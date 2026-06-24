from operaciones2 import *

def ejecutar_sistema():
    """Coordina la interacción general del sistema."""
    
    inventario_peliculas = []
    print("Inicializando Sistema Core...")
    while True:
        try:
            mostrar_menu()
            opcion = input("Seleccione una operación [1-6]: ").strip()
            if opcion == "1":
                agregar_pelicula(inventario_peliculas)
            elif opcion == "2":
                listar_peliculas(inventario_peliculas)
            elif opcion == "3":
                buscar_pelicula(inventario_peliculas)
            elif opcion == "4":
                actualizar_pelicula(inventario_peliculas)
            elif opcion == "5":
                eliminar_pelicula(inventario_peliculas)
            elif opcion == "6":
                print("\n👋 Cerrando sesión. ¡Hasta pronto!\n")
                break
            else:
                print("⚠️ Comando desconocido. Utilice un número del 1 al 6.")
        except KeyboardInterrupt:
            print("\n\n⚠️ Interrupción forzada del usuario detectada. Saliendo...")
            break
        except Exception as e:
            print(f"\n❌ Se produjo un fallo interno inesperado: {e}")

if __name__ == "__main__":
    ejecutar_sistema()