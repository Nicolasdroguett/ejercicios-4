def sumar(a, b):
	return a + b


def restar(a, b):
	return a - b


def multiplicar(a, b):
	return a * b


def dividir(a, b):
	if b != 0:
		return a / b
	else:
		return "No se puede dividir por cero."


def main():
	seguir_programa = True
	while seguir_programa:
		print("\n--- CALCULADORA ---")
		print("1. Sumar")
		print("2. Restar")
		print("3. Multiplicar")
		print("4. Dividir")
		print("5. Salir")
		opcion = input("Seleccione una opción: ").strip()

		if opcion in ("1", "2", "3", "4"):
			entrada_valida = False
			while not entrada_valida:
				try:
					num1 = float(input("Ingrese el primer número: "))
					num2 = float(input("Ingrese el segundo número: "))
					entrada_valida = True
				except ValueError:
					print("Debe ingresar números válidos.")

			if opcion == "1":
				print("Resultado:", sumar(num1, num2))
			elif opcion == "2":
				print("Resultado:", restar(num1, num2))
			elif opcion == "3":
				print("Resultado:", multiplicar(num1, num2))
			else:
				print("Resultado:", dividir(num1, num2))

		elif opcion == "5":
			seguir_programa = False
			print("Programa finalizado.")
		else:
			print("Opción inválida.")


if __name__ == "__main__":
	main()