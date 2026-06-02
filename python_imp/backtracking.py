import math

def vector_minimo(matriz):
    res = []
    for i in range(len(matriz)):
        min_val = matriz[i][0] # Nota: Evité usar la palabra reservada 'min' de Python, pero la lógica es idéntica
        for j in range(len(matriz[0])):
            if min_val > matriz[i][j]:
                min_val = matriz[i][j]
        res.append(min_val)
    return res

def suma_desde_i(v, i):
    res = 0
    for j in range(i, len(v)):
        res += v[j]
    return res

def encontrar_camino_backtracking(energia, i, j, n, m, min_actual, energia_actual, min_camino, energia_min, vector_min_abs):
    if i < 0 or j < 0 or i >= n or j >= m: # Caso base (Se pasa de la matriz)
        return

    min_actual[i] = j # Indexamos desde 0
    energia_actual += energia[i][j] # Sumo la energia

    # Poda de optimalidad
    if energia_actual + suma_desde_i(vector_min_abs, i + 1) > energia_min[0]:
        return
    # encuentra el vector de menor posible energia, se fija si la suma de energia actual +
    # la menor suma posible desde el i que se encuentra la recursion es mayor a la energia minima

    if i == n - 1: # LLegue hasta el final
        if energia_actual < energia_min[0]: # Verifico si hay nuevo minimo
            energia_min[0] = energia_actual
            min_camino[:] = min_actual[:] # Copio los valores al camino definitivo
        return

    # Usamos [:] para emular el paso por valor de C++ para min_actual
    encontrar_camino_backtracking(energia, i + 1, j - 1, n, m, min_actual[:], energia_actual, min_camino, energia_min, vector_min_abs) # Abajo izq
    encontrar_camino_backtracking(energia, i + 1, j, n, m, min_actual[:], energia_actual, min_camino, energia_min, vector_min_abs) # Abajo 
    encontrar_camino_backtracking(energia, i + 1, j + 1, n, m, min_actual[:], energia_actual, min_camino, energia_min, vector_min_abs) # Abajo der

def encontrarSeamBacktracking(energia):
    n = len(energia)
    if n == 0:
        return []
    m = len(energia[0])
    if m == 0:
        return []

    min_camino = []
    min_actual = [0] * n
    # Usamos una lista para emular la referencia (double&) de C++
    energia_min = [math.inf] 
    vector_min_abs = vector_minimo(energia)
    
    for j in range(m):
        # Usamos min_actual[:] para asegurar el paso por valor inicial
        encontrar_camino_backtracking(energia, 0, j, n, m, min_actual[:], 0, min_camino, energia_min, vector_min_abs)

    return min_camino