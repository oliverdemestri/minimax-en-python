"""
board.py - Tablero del juego Gato y Ratón
"""

celda_vacia = "."
gato = "G"
raton = "R"


class Board:
    def __init__(self, size: int):

        self.size = size

        self.grid = []
        for fila in range(size):
            fila_nueva = []
            for columna in range(size):
                fila_nueva.append(celda_vacia)
            self.grid.append(fila_nueva)

    def display(self, cat_pos, mouse_pos):
        """Imprime el tablero en consola con bordes."""
        size = self.size
        col_headers = "   " + "  ".join(str(c) for c in range(size))
        separator = "  +" + "---" * size + "+"

        print(col_headers)
        print(separator)
        for r in range(size):
            row_str = f"{r} |"
            for c in range(size):
                if (r, c) == cat_pos:
                    row_str += f" {gato} "
                elif (r, c) == mouse_pos:
                    row_str += f" {raton} "
                else:
                    row_str += f" {celda_vacia} "
            row_str += "|"
            print(row_str)
        print(separator)
        print(f"\n  {gato} = Gato (IA)   {raton} = Ratón (Tú)\n")
