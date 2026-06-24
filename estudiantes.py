def registrar_estudiante(registro_academico):
    """Incorpora un alumno validando estrictamente edad y promedios."""
    nombre = input("Nombre: ").strip().title()
    apellido = input("Apellido: ").strip().title()
    if not nombre or not apellido:
        print("⚠️ Identidad incompleta.")
        return
    try:
        edad = int(input("Edad actual: "))
        if edad < 15 or edad > 99:
            print("⚠️ Edad ilógica para el sistema.")
            return
        promedio = float(input("Promedio GPA Acumulado (0.0 - 5.0): "))
        if promedio < 0.0 or promedio > 5.0:
            print("⚠️ El promedio excede la escala normalizada.")
            return
    except ValueError:
        print("⚠️ Error de parseo numérico (Se esperaban dígitos).")
        return
    carrera = input("Programa académico: ").strip().title()
    alumno = {
        "nombre_completo": f"{nombre} {apellido}",
        "edad": edad,
        "carrera": carrera if carrera else "Indefinida",
        "gpa": promedio
    }
    registro_academico.append(alumno)
    print("✅ Alumno empadronado exitosamente.")


def calcular_metricas(registro_academico):
    """Evalúa la lista completa extrayendo inteligencia de los datos."""
    if not registro_academico:
        print("\n📊 Insuficientes datos para modelar estadísticas.")
        return
    total = len(registro_academico)

    sumatoria_gpa = sum(estudiante["gpa"] for estudiante in registro_academico)
    promedio_institucional = sumatoria_gpa / total
    mejor_alumno = max(registro_academico, key=lambda x: x["gpa"])
    print("\n" + "="*40)
    print(" INFORME INSTITUCIONAL")
    print("="*40)
    print(f"🎓 Población Estudiantil : {total}")
    print(f"📈 Promedio Global (GPA) : {promedio_institucional:.2f}")
    print(f"🥇 Alumno Sobresaliente : {mejor_alumno['nombre_completo']} ({mejor_alumno['gpa']})")
    print("="*40)


def mostrar_menu_estudiantes():
    """Muestra las opciones disponibles para el usuario."""
    print("\n" + "=" * 40)
    print(" SISTEMA DE REGISTRO DE ESTUDIANTES")
    print("=" * 40)
    print("1. Registrar estudiante")
    print("2. Calcular métricas")
    print("3. Salir")
    print("=" * 40)


if __name__ == "__main__":
    registro_academico = []
    while True:
        mostrar_menu_estudiantes()
        opcion = input("Seleccione una opción [1-3]: ").strip()
        if opcion == "1":
            registrar_estudiante(registro_academico)
        elif opcion == "2":
            calcular_metricas(registro_academico)
        elif opcion == "3":
            print("\n👋 Cerrando el sistema de estudiantes. Hasta pronto.")
            break
        else:
            print("⚠️ Opción inválida. Seleccione 1, 2 o 3.")