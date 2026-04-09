"""
game.py - Lógica del juego: turnos, entrada del jugador y condiciones de fin.
"""

from board import Board
from minimax import best_cat_move, get_moves

# Turnos máximos según tamaño de tablero
MAX_TURNS_MAP = {4: 20, 5: 30, 6: 40}

MOVE_KEYS = {
    "w": (-1, 0),
    "s": (1, 0),
    "a": (0, -1),
    "d": (0, 1),
}


def get_initial_positions(size):
    """
    Posiciones iniciales: el gato en una esquina, el ratón en la opuesta.
    """
    cat_pos = (0, 0)
    mouse_pos = (size - 1, size - 1)
    return cat_pos, mouse_pos


def ask_player_move(mouse_pos, board_size):
    """
    Solicita al jugador (ratón) su movimiento mediante teclado.
    Retorna la nueva posición si es válida.
    """
    print("  Movimientos: W=Arriba  S=Abajo  A=Izquierda  D=Derecha")
    valid_moves = get_moves(mouse_pos, board_size)

    while True:
        raw = input("  Tu movimiento: ").strip().lower()
        if raw not in MOVE_KEYS:
            print("  ⚠  Tecla inválida. Usa W/A/S/D.")
            continue
        dr, dc = MOVE_KEYS[raw]
        nueva_pos = (mouse_pos[0] + dr, mouse_pos[1] + dc)
        if nueva_pos not in valid_moves:
            print("  ⚠  Movimiento fuera del tablero.")
            continue
        return nueva_pos


def run_game(size: int):
    """Ejecuta una partida completa."""
    board = Board(size)
    cat_pos, mouse_pos = get_initial_positions(size)
    max_turns = MAX_TURNS_MAP[size]
    turns_left = max_turns
    turn_number = 0

    print("\n" + "=" * 40)
    print("   🐱 GATO vs RATÓN — Minimax Lab 🐭")
    print("=" * 40)
    print(f"  Tablero: {size}x{size}  |  Turnos máximos: {max_turns}")
    print(f"  Gato empieza en (0,0) — Ratón en ({size-1},{size-1})")
    print("  ¡Sobrevive el mayor tiempo posible!\n")

    while turns_left > 0:
        turn_number += 1
        print(f"─── Turno {turn_number} / {max_turns}  (turnos restantes: {turns_left}) ───")
        board.display(cat_pos, mouse_pos)

        # --- Turno del Ratón (jugador humano) ---
        print("  🐭 Tu turno (Ratón):")
        mouse_pos = ask_player_move(mouse_pos, size)

        # ¿El ratón se movió sobre el gato?
        if mouse_pos == cat_pos:
            board.display(cat_pos, mouse_pos)
            print("\n💀 El gato te atrapó. ¡Perdiste!\n")
            return

        turns_left -= 1

        if turns_left == 0:
            break

        # --- Turno del Gato (Minimax IA) ---
        print("\n  🐱 El Gato piensa...")
        cat_pos = best_cat_move(cat_pos, mouse_pos, size, turns_left)
        print(f"  🐱 El Gato se mueve a {cat_pos}")

        # ¿El gato atrapó al ratón?
        if cat_pos == mouse_pos:
            board.display(cat_pos, mouse_pos)
            print("\n💀 ¡El Gato te atrapó! ¡Perdiste!\n")
            return

    # El ratón sobrevivió todos los turnos
    board.display(cat_pos, mouse_pos)
    print("\n🎉 ¡Sobreviviste todos los turnos! ¡El Ratón gana!\n")
