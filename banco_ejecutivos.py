"""
Programa de Administración de Ejecutivos
Banco Nacional de Desarrollo
"""

def validar_cantidad():
    """Valida que se ingrese un número entero positivo para la cantidad de ejecutivos"""
    while True:
        try:
            cantidad = int(input("¿Cuántos ejecutivos deseas registrar? "))
            if cantidad > 0:
                return cantidad
            else:
                print("¡Transacción inválida! Ingresa un entero positivo para continuar.")
        except ValueError:
            print("¡Transacción inválida! Ingresa un entero positivo para continuar.")


def validar_codigo():
    """Valida que el código tenga mínimo 6 caracteres y sin espacios"""
    while True:
        codigo = input("Ingresa el código del empleado (mínimo 6 caracteres, sin espacios): ")
        
        # Verificar longitud mínima
        if len(codigo) < 6:
            print("El código debe tener al menos 6 caracteres.")
            continue
        
        # Verificar que no tenga espacios
        if " " in codigo:
            print("El código no debe incluir espacios.")
            continue
        
        return codigo


def validar_antiguedad():
    """Valida que se ingrese un número entero positivo para la antigüedad"""
    while True:
        try:
            antiguedad = int(input("Ingresa los años de antigüedad laboral (número entero positivo): "))
            if antiguedad > 0:
                return antiguedad
            else:
                print("¡Error financiero! Ingresa un número entero positivo para la antigüedad.")
        except ValueError:
            print("¡Error financiero! Ingresa un número entero positivo para la antigüedad.")


def clasificar_ejecutivo(antiguedad):
    """Clasifica al ejecutivo según su antigüedad laboral"""
    if antiguedad > 3:
        return "Gerente Ejecutivo"
    else:
        return "Analista Financiero"


def main():
    print("=" * 60)
    print("SISTEMA DE ADMINISTRACIÓN DE EJECUTIVOS")
    print("Banco Nacional de Desarrollo")
    print("=" * 60)
    print()
    
    
    cantidad = validar_cantidad()
    print()
    
   
    gerentes = 0
    analistas = 0
    
    ejecutivos = []
    
   
    for i in range(1, cantidad + 1):
        print(f"\n--- Registro del Ejecutivo {i} ---")
        codigo = validar_codigo()
        antiguedad = validar_antiguedad()

        clasificacion = clasificar_ejecutivo(antiguedad)
        
        ejecutivos.append({
            'codigo': codigo,
            'antiguedad': antiguedad,
            'clasificacion': clasificacion
        })
      
        if antiguedad > 3:
            tipo_ejecutivo = "Gerente Ejecutivo"
            total_gerentes += 1 
        else:   
            tipo_ejecutivo = "Analista Financiero"
            total_analistas += 1
        
        print(f"✓ {codigo} registrado como {clasificacion}")
    
   
    print()
    print("=" * 60)
    print("RESUMEN DE REGISTRO")
    print("=" * 60)
    print()
    print(f"¡El banco cuenta con {gerentes} Gerentes Ejecutivos y {analistas} Analistas Financieros! ¡Operaciones autorizadas!")
    print()
    
    print("Detalles de Ejecutivos Registrados:")
    print("-" * 60)
    for i, ejecutivo in enumerate(ejecutivos, 1):
        print(f"{i}. Código: {ejecutivo['codigo']} | Antigüedad: {ejecutivo['antiguedad']} años | {ejecutivo['clasificacion']}")
    print()


if __name__ == "__main__":
    main()
