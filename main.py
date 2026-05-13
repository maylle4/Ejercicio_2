# Programa: Cajero automático

print("¡Hola! Bienvenido a mi programa de Cajero Automático ")
nombre = input("Por favor, ingresa tu nombre: ")

print("Mucho gusto,", nombre)
print("Este es el menu para el cajero automatico")
opcion = 0
while opcion != 4:
    print("\n1. Consultar saldo actual")
    print("2. Depositar dinero")
    print("3. Retirar dinero")
    print("4. Salir del programa")

    opcion = int(input("Ingrese una opción: "))