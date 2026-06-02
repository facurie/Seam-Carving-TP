import math

# Funcion para el bottom-up iterativo
def reconstruir_solucion(pd):
    n = len(pd)
    m = len(pd[0])
    
    # Busco minimo ultima fila
    j_actual = 0

    for j in range(1, m):
        if pd[n-1][j] < pd[n-1][j_actual]:
            j_actual = j

    # Reconstruyo solucion
    res = [0] * n # Vector solucion optima
    res[n-1] = j_actual # Indexado desde 0
    
    i_actual = n - 1

    while i_actual > 0:
        # Caso borde izq
        if j_actual == 0: 
            izq = math.inf 
        else: 
            izq = pd[i_actual - 1][j_actual - 1] 
            
        medio = pd[i_actual - 1][j_actual]
        
        # Caso borde der
        if j_actual == m - 1: 
            der = math.inf 
        else: 
            der = pd[i_actual - 1][j_actual + 1] 

        minimo = min(izq, min(medio, der))
        
        if minimo == izq:
            j_actual = j_actual - 1
        elif minimo == der:
            j_actual = j_actual + 1

        res[i_actual - 1] = j_actual # Indexado desde 0
        i_actual -= 1
    
    return res


def encontrar_camino_pd(energia, pd):
    n = len(energia)
    m = len(energia[0])

    # Rellenamos la primera fila
    for j in range(m):
        pd[0][j] = energia[0][j]

    # Rellenamos la matriz
    for i in range(1, n):

        # Borde izquierdo
        pd[i][0] = min(pd[i-1][0], pd[i-1][1]) + energia[i][0]

        # Casos del medio
        for j in range(1, m - 1):
            izq = pd[i-1][j-1]
            medio = pd[i-1][j]
            der = pd[i-1][j+1]
        
            pd[i][j] = min(min(izq, medio), der) + energia[i][j]

        # Borde derecho
        pd[i][m-1] = min(pd[i-1][m-1], pd[i-1][m-2]) + energia[i][m-1]

    return reconstruir_solucion(pd)


def encontrarSeamPD(energia):
    n = len(energia)
    if n == 0: 
        return [] # Matriz vacia
    
    m = len(energia[0])
    if m == 0: 
        return [] # Matrz con 0 columnas

    if m == 1: # Caso unica columna
        return [1] * n
    
    # Memoización: Matriz de n filas x m columnas inicializada en 0.0
    pd = [[0.0 for _ in range(m)] for _ in range(n)] 
    res = encontrar_camino_pd(energia, pd)

    return res