# Proyecto: Piedra, Papel o Tijera
# Asignatura: Logica de Programacion

import random

# Mensaje de bienvenida
print("Bienvenido al juego Piedra, Papel o Tijera")

# Inicializacion de variables
repetir = 1
# Menu de opciones
print("1. Piedra")
print("2. Papel")
print("3. Tijera")

# Eleccion del jugador
jugador = int(input("Seleccione una opcion del 1 al 3: "))

# Eleccion aleatoria de la computadora
computadora = random.randint(1, 3)

# Presentacion de las elecciones
print("Tu eleccion fue:", jugador)
print("La computadora eligio:", computadora)