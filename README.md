# minimax-en-python
El Laberinto del Gato y el Ratón: Un Duelo de Inteligencias en Python
# 🧪 Minimax Lab — El Laberinto del Gato y el Ratón

## ¿Qué es esto?
Un simulador de persecución por turnos en consola donde **tú eres el Ratón** y la **IA es el Gato**, usando el algoritmo **Minimax**.

## Cómo ejecutar
```bash
py main.py
```

## Estructura de archivos
| Archivo | Descripción |
|---|---|
| `main.py` | Punto de entrada, menú, selección de tablero |
| `board.py` | Clase tablero: matriz, visualización en consola |
| `game.py` | Lógica de turnos, entrada del jugador, condiciones de fin |
| `minimax.py` | Algoritmo Minimax con poda Alpha-Beta |

## Reglas
- Tableros: **4x4**, **5x5** o **6x6**
- Movimientos: **4 direcciones** (W/A/S/D)
- El **Ratón (tú)** mueve primero cada turno
- El **Gato (IA)** calcula el mejor movimiento con Minimax
- Ganas si sobrevives todos los turnos; pierdes si el gato te atrapa

## Condiciones de fin
| Condición | Resultado |
|---|---|
| Gato llega a la misma celda que el Ratón | 💀 Pierdes |
| Sobrevives todos los turnos | 🎉 Ganas |

## Algoritmo Minimax
- El **Gato** es el **minimizador**: quiere reducir la distancia Manhattan al Ratón
- El **Ratón** (simulado en el árbol) es el **maximizador**: quiere maximizar la distancia
- Profundidad de búsqueda: 4 para tableros 4x4/5x5, 3 para 6x6

## Lo que funcionó bien
- La heurística de distancia Manhattan es simple pero efectiva

## El mayor "¡ajá!"
Darse cuenta de que en el árbol Minimax, el Ratón no es el jugador humano real sino una **simulación óptima**; esto hace que el Gato asuma siempre el peor caso posible para él.

## Librerías usadas
Solo librerías estándar de Python: `math`, `copy` (implícito en lógica de posiciones).
