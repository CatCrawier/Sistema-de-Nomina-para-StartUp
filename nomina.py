# Constantes

import re


salario_minimo = 1300000
tope_auxilio = 2 * salario_minimo
auxilio_transporte = 160000
descuento_salud_pension = 0.08

# Almacenamiento

empleados = []

# Opcion 1

def registrar_empleado():
    print("\nRegistrar nuevo empleado")
    nombre = input("Nombre: ").strip()

    while True:
        try:
            salario_base = float(input("Salario base: "))
            if salario_base <= 0:
                print("El salario base debe ser mayor a 0")
                continue
            break
        except ValueError:
            print("El salario base debe ser un número válido")

    while True:
        try:
            dias_trabajados = int(input("Días trabajados (max 30): "))
            if not (1 <= dias_trabajados <= 30):
                print("El número de días trabajados debe estar entre 1 y 30")
                continue
            break
        except ValueError:
            print("El número de días trabajados debe ser un número entero válido")

    empleado = {
        "nombre": nombre,
        "salario_base": salario_base,
        "dias_trabajados": dias_trabajados,
    }
    empleados.append(empleado)
    print(f"\nEmpleado {nombre} registrado exitosamente")

# Menu principal

def menu():
    print("\n--- Sistema de Nominas StartUp ---")

    while True:
        print("\nOpciones:")
        print("1. Registrar nuevo empleado")
        print("2. Calcular nómina")
        print("3. Salir")

        opcion = input("\nSeleccione una opción: ").strip()

        if opcion == "1":
            registrar_empleado()
        elif opcion == "2":
            print("\n[Opcion 2 en desarrollo]")
        elif opcion == "3":
            print("\nSaliendo del programa...\n")
            break
        else:
            print("\nOpción inválida. Por favor, seleccione una opción válida.")

if __name__ == "__main__":
    menu()