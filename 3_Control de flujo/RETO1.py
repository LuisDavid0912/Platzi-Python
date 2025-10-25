elementos = "Piedra", "Papel", "Tijera"

usuario1 = input("Jugador 1, elige tu elemento: ")
usuario2 = input("Jugador 2, elige tu elemento: ")

if usuario1 == usuario2:
    print("Empate")
elif (usuario1 == "Piedra" and usuario2 == "Tijera") or (usuario1 == "Papel" and usuario2 == "Piedra") or (usuario1 == "Tijera" and usuario2 == "Papel"):
    print("Jugador 1 gana")
else:
    print("Jugador 2 gana")