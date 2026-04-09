from game import run_game

def presentacion():
    print("""
╔══════════════════════════════════════════╗
║     🧪  MINIMAX LAB — Laberinto          ║
║         del Gato y el Ratón  🧀          ║
╚══════════════════════════════════════════╝
  Eres el RATÓN. La IA (minimax) es el GATO.
  Sobrevive la mayor cantidad de turnos para escapar del Gato
""")


def choose_board_size():
    print("  Elige el tamaño del tablero:\n  [1] 4x4  (fácil) \n  [2] 5x5  (normal)  \n  [3] 6x6  (difícil)")
    opciones_tablero = {"1": 4, "2": 5, "3": 6}
    while True:
        choice = input("\n  Tu elección (1/2/3): ").strip()
        if choice in opciones_tablero:
            return opciones_tablero[choice]
        print("  ⚠  Opción inválida. Ingresa 1, 2 o 3.")


def main():
    presentacion()
    while True:
        size = choose_board_size()
        run_game(size)

        print("  ¿Quieres jugar de nuevo? \n  [1] Sí \n  [2] No")
        again = input("  Tu elección (1/2): ").strip()
        if again != "1":
            print("\n  ¡Espero que nos encontremos pronto! 🧀\n")
            break


if __name__ == "__main__":
    main()
