import math

def encontrar_camino(energia, i, j, n, m, min_actual, energia_actual, min_camino, energia_min):
    if i < 0 or j < 0 or i >= n or j >= m: # Caso base (Se pasa de la matriz)
        return

    min_actual[i] = j # Indexando desde 0
    energia_actual += energia[i][j] # Sumo la energia

    if i == n - 1: # LLegue hasta el final
        if energia_actual < energia_min[0]: # Verifico si hay nuevo minimo
            energia_min[0] = energia_actual
            min_camino[:] = min_actual[:] # Copio los valores al camino definitivo
        return

    # Usamos [:] para emular el paso por valor de C++ para min_actual
    encontrar_camino(energia, i + 1, j - 1, n, m, min_actual[:], energia_actual, min_camino, energia_min) # Abajo izq
    encontrar_camino(energia, i + 1, j, n, m, min_actual[:], energia_actual, min_camino, energia_min) # Abajo 
    encontrar_camino(energia, i + 1, j + 1, n, m, min_actual[:], energia_actual, min_camino, energia_min) # Abajo der


def encontrarSeamFuerzaBruta(energia):
    n = len(energia)
    if n == 0:
        return []

    m = len(energia[0])
    if m == 0:
        return []

    min_camino = [0] * n
    min_actual = [0] * n
    # Usamos una lista para emular la referencia (double&) de C++
    energia_min = [math.inf] 

    for j in range(m):
        # Usamos min_actual[:] para asegurar el paso por valor inicial
        encontrar_camino(energia, 0, j, n, m, min_actual[:], 0, min_camino, energia_min)

    return min_camino