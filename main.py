# Programa: Cajero automático

print("¡Hola! Bienvenido a mi programa de Cajero Automático")
nombre = input("Por favor, ingresa tu nombre: ")

print("Mucho gusto,", nombre)
print("Con este programa podrás consultar tu saldo, depositar dinero y retirar dinero.")

saldo = 1000
opcion = 0

print("Tu cuenta tiene un saldo inicial de $1000.")

while opcion != 4:

    print(" MENÚ DEL CAJERO ")
    print("1. Consultar saldo actual")
    print("2. Depositar dinero")
    print("3. Retirar dinero")
    print("4. Salir del programa")

    opcion = int(input("Ingresa una opción: "))

    if opcion == 1:
        print(nombre + ", tu saldo actual es de: $", saldo)

    elif opcion == 2:
        deposito = float(input("Ingresa el valor a depositar: $"))
        saldo = saldo + deposito
        print("Depósito realizado con éxito.")
        print("Tu nuevo saldo es de: $", saldo)

    elif opcion == 3:
        retiro = float(input("Ingresa el valor a retirar: $"))
        saldo = saldo - retiro
        print("Retiro realizado con éxito.")
        print("Tu nuevo saldo es de: $", saldo)

    elif opcion == 4:
        print("Gracias por usar este cajero automático,", nombre + ".")

    else:
        print("La opción ingresada no es válida.")