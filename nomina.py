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

# Opcion 2

def calcular_nomina():
    print("\nCalcular nómina")

    if not empleados:
        print("\nNo hay empleados registrados")
        return
    
    print(f"\n{'Nombre':<20} {'Salario Base':>14} {'Dias':>5}"
    f"{'Auxilio':>10} {'Descuento':>11} {'Neto a Pagar':>14}")
    print("-" * 80)

    for empleado in empleados:
        salario_proporcional = empleado["salario_base"] * (empleado["dias_trabajados"] / 30)

        auxilio = auxilio_transporte if empleado["salario_base"] < tope_auxilio else 0

        descuento = salario_proporcional * descuento_salud_pension

        neto_a_pagar = salario_proporcional + auxilio - descuento

        print(
            f"{empleado['nombre']:<20}"
            f"${empleado['salario_base']:>13,.0f}"
            f"{empleado['dias_trabajados']:>5}"
            f"${auxilio:>9,.0f}"
            f"${descuento:>10,.0f}"
            f"${neto_a_pagar:>13,.0f}"
        )

    print("-" * 80)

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
            calcular_nomina()
        elif opcion == "3":
            print("\nSaliendo del programa...\n")
            break
        else:
            print("\nOpción inválida. Por favor, seleccione una opción válida.")

if __name__ == "__main__":
    menu()