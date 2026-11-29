# Proyecto: Piedra, Papel o Tijera
# Asignatura: Logica de Programacion

import random

# Mensaje de bienvenida
print("Bienvenido al juego Piedra, Papel o Tijera")

# Inicializacion de variables
repetir = 1

# Bucle principal del juego
while repetir != 0:

    # Menu de opciones
    print("1. Piedra")
    print("2. Papel")
    print("3. Tijera")

    # Eleccion del jugador
    jugador = int(input("Seleccione una opcion del 1 al 3: "))

    # Validacion de la eleccion del jugador
    while jugador != 1 and jugador != 2 and jugador != 3:
        print("Opcion incorrecta. Intente nuevamente.")
        jugador = int(input("Seleccione una opcion del 1 al 3: "))

    # Eleccion aleatoria de la computadora
    computadora = random.randint(1, 3)

    # Determinacion del empate
    if jugador == computadora:
        resultado = "Empate"

    # Determinacion de la victoria
    elif (jugador == 1 and computadora == 3) or \
         (jugador == 2 and computadora == 1) or \
         (jugador == 3 and computadora == 2):
        resultado = "Victoria"

    # Determinacion de la derrota
    else:
        resultado = "Derrota"

    # Presentacion de los resultados
    print("Tu eleccion fue:", jugador)
    print("La computadora eligio:", computadora)
    print("Resultado:", resultado)

    # Decision de volver a jugar
    repetir = int(input("Desea jugar nuevamente? 1. Si / 0. No: "))

    # Validacion de la decision de repetir
    while repetir != 1 and repetir != 0:
        print("Opcion incorrecta. Intente nuevamente.")
        repetir = int(input("Desea jugar nuevamente? 1. Si / 0. No: "))

# Mensaje de despedida
print("Gracias por jugar. Hasta pronto!")