# Programa: Cajero automático
# En este programa el usuario puede consultar su saldo,
# depositar dinero, retirar dinero y salir del sistema.

# Le doy la bienvenida al usuario.
print("Hello, bienvenido a mi programa de Cajero Automático.")
nombre = input("Por favor, ingresa tu nombre: ")

# Saludo al usuario y explico para qué sirve el programa.
print("Mucho gusto,", nombre)
print("Con este programa podrás consultar tu saldo, depositar dinero y retirar dinero.")

# Saldo inicial de la cuenta.
saldo = 1000

# Variable donde guardaré el historial de operaciones.
historial = ""

# Variable que controla el menú.
opcion = 0

# Variable para contar cuántas operaciones realizó el usuario.
contador = 0

print("Tu cuenta tiene un saldo inicial de $1000.")

# El menú se repite hasta que el usuario elija salir.
while opcion != 4:

    print(" MENÚ DEL CAJERO ")
    print("1. Consultar saldo actual")
    print("2. Depositar dinero")
    print("3. Retirar dinero")
    print("4. Salir del programa")

    # Pido la opción al usuario.
    opcion = int(input("Ingresa una opción: "))

    # Opción 1: Consultar saldo.
    if opcion == 1:
        print(nombre + ", tu saldo actual es de: $", saldo)

        historial = historial + "Consultó el saldo. "
        contador = contador + 1

    # Opción 2: Depositar dinero.
    elif opcion == 2:
        deposito = float(input("Ingresa el valor a depositar: $"))

        if deposito > 0:
            saldo = saldo + deposito
            print("Depósito realizado con éxito.")
            print("Tu nuevo saldo es de: $", saldo)

            historial = historial + "Depositó $" + str(deposito) + ". "
            contador = contador + 1
        else:
            print("El valor ingresado no es válido.")

    # Opción 3: Retirar dinero.
    elif opcion == 3:
        retiro = float(input("Ingresa el valor a retirar: $"))

        if retiro > 0 and retiro <= saldo:
            saldo = saldo - retiro
            print("Retiro realizado con éxito.")
            print("Tu nuevo saldo es de: $", saldo)

            historial = historial + "Retiró $" + str(retiro) + ". "
            contador = contador + 1
        else:
            print("Saldo insuficiente o valor inválido.")

    # Opción 4: Salir.
    elif opcion == 4:
        print("Gracias por usar este cajero automático,", nombre + ".")

    # Opción inválida.
    else:
        print("La opción ingresada no es válida.")

# Mostrar el historial de operaciones.
print(" HISTORIAL DE OPERACIONES ")

if historial == "":
    print("No se realizaron operaciones.")
else:
    print(historial)

# Mostrar el total de operaciones usando un ciclo for.
print("Número de operaciones realizadas:")

for i in range(contador):
    print("Operación", i + 1)


print("Saldo final de la cuenta: $", saldo)

print("Hasta luego,", nombre + ".")