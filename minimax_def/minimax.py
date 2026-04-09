"""
minimax.py - Algoritmo Minimax para el Gato (IA)

El Gato es el minimizador: quiere REDUCIR la distancia al Ratón.
El Ratón es el maximizador: quiere AUMENTAR la distancia.
"""

direcciones = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # arriba, abajo, izq, der

# Profundidad
DEPTH_MAP = 4


def manhattan(pos1, pos2) -> int:
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])


def get_moves(pos, size):
    """Retorna los movimientos válidos desde una posición."""
    fila, columna = pos
    moves = []
    for dr, dc in direcciones:
        nr, nc = fila + dr, columna + dc
        if 0 <= nr < size and 0 <= nc < size:
            moves.append((nr, nc))
    return moves


def is_terminal(cat_pos, mouse_pos, depth, max_turns):
    """Verifica si el estado es terminal."""
    if cat_pos == mouse_pos:
        return True  # Gato atrapó al ratón
    if depth == 0:
        return True  # Límite de profundidad
    if max_turns <= 0:
        return True  # Se acabaron los turnos
    return False


def evaluate(cat_pos, mouse_pos, size, turns_left) -> int:
    """
    Función de evaluación heurística.
    - Si el gato atrapa al ratón: valor muy negativo (malo para ratón).
    - Cuanto mayor la distancia, mejor para el ratón (maximizador).
    """
    if cat_pos == mouse_pos:
        return -1000  # Gato ganó → peor para el ratón
    dist = manhattan(cat_pos, mouse_pos)
    return int(dist * 10)


def minimax(cat_pos, mouse_pos, size, depth, is_cat_turn, turns_left) -> int:
    """
    - is_cat_turn=True  → minimizador (gato quiere acercarse)
    - is_cat_turn=False → maximizador (ratón quiere alejarse)
    """
    if is_terminal(cat_pos, mouse_pos, depth, turns_left):
        return evaluate(cat_pos, mouse_pos, size, turns_left)

    if is_cat_turn:
        best = 999999
        for move in get_moves(cat_pos, size):
            val = minimax(move, mouse_pos, size, depth - 1, False, turns_left - 1)
            best = min(best, val)
        return best
    else:
        best = -999999
        for move in get_moves(mouse_pos, size):
            val = minimax(cat_pos, move, size, depth - 1, True, turns_left - 1)
            best = max(best, val)
        return best

def best_cat_move(cat_pos, mouse_pos, size, turns_left):
    """
    Calcula el mejor movimiento para el Gato usando Minimax.
    Retorna la posición (fila, col) óptima.
    """
    depth = DEPTH_MAP
    best_val = 999999
    best_move = cat_pos

    for move in get_moves(cat_pos, size):
        val = minimax(move, mouse_pos, size, depth - 1, False, turns_left - 1)
        if val < best_val:
            best_val = val
            best_move = move

    return best_move