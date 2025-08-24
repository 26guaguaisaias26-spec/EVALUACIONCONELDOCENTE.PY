import random  # Para elecciones aleatorias

opciones = ["piedra", "papel", "tijeras"]

print("🎮 Bienvenido al juego Piedra, Papel o Tijeras")
print("Escribe tu elección: piedra, papel o tijeras")

usuario = input("Tu elección: ").lower()

if usuario not in opciones:
    print("⚠ Opción no válida. Intenta de nuevo.")
else:
    computadora = random.choice(opciones)
    print(f"La computadora eligió: {computadora}")

    if usuario == computadora:
        print("🤝 ¡Empate!")
    elif (
        (usuario == "piedra" and computadora == "tijeras") or
        (usuario == "papel" and computadora == "piedra") or
        (usuario == "tijeras" and computadora == "papel")
    ):
        print("🎉 ¡Ganaste!")
    else:
        print("💻 La computadora gana.")



