# Programa: Cajero automático

print("¡Hola! Bienvenido a mi programa de Cajero Automático ")
nombre = input("Por favor, ingresa tu nombre: ")

print("Mucho gusto,", nombre)
print("Con este programa podrás consultar tu saldo, depositar dinero y retirar dinero.")

# Saldo inicial
saldo = 1000

# Variable donde se guardará el historial de operaciones
historial = ""

# Variable para guardar la opción del usuario
opcion = 0

# Variable para contar cuántas operaciones se realizaron
contador = 0

print("Tu cuenta tiene un saldo inicial de $1000.")

# El menú se repite hasta que el usuario elija salir
while opcion != 4:

    print(" MENÚ DEL CAJERO ")
    print("1. Consultar saldo actual")
    print("2. Depositar dinero")
    print("3. Retirar dinero")
    print("4. Salir del programa")

    opcion = int(input("Ingresa una opción: "))

    # Consultar saldo
    if opcion == 1:
        print(nombre + ", tu saldo actual es de: $", saldo)

        historial = historial + "Consultó el saldo."
        contador = contador + 1

    # Depositar dinero
    elif opcion == 2:
        deposito = float(input("Ingresa el valor a depositar: $"))

        # En este paso todavía no se agregan validaciones
        saldo = saldo + deposito

        print("Depósito realizado con éxito.")
        print("Tu nuevo saldo es de: $", saldo)

        historial = historial + "Depositó $" + str(deposito) + "."
        contador = contador + 1

    # Retirar dinero
    elif opcion == 3:
        retiro = float(input("Ingresa el valor a retirar: $"))

        # En este paso todavía no se agregan validaciones
        saldo = saldo - retiro

        print("Retiro realizado con éxito.")
        print("Tu nuevo saldo es de: $", saldo)

        historial = historial + "Retiró $" + str(retiro) + "."
        contador = contador + 1

    # Salir del programa
    elif opcion == 4:
        print("Gracias por usar este cajero automático,", nombre + ".")

    # Opción inválida
    else:
        print("La opción ingresada no es válida.")

# Mostrar historial al final
print(" HISTORIAL DE OPERACIONES ")

if historial == "":
    print("No se realizaron operaciones.")
else:
    print(historial)

# Mostrar el número de operaciones usando un ciclo for
print("Número de operaciones realizadas:")

for i in range(contador):
    print("Operación", i + 1)

# Mostrar saldo final y despedida
print("Saldo final de la cuenta: $", saldo)
print("Hasta luego,", nombre + ". ¡Vuelve pronto!")