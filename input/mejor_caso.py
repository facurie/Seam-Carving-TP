import numpy as np
import os

def matriz_min_col_izq(n, m):
    matriz = np.random.uniform(2, 10, (n, m))  # valores grandes
    matriz[:, 0] = 1  # columna izquierda barata
    return matriz

# inputs
n = int(input("Filas (n): "))
m = int(input("Columnas (m): "))

matriz = matriz_min_col_izq(n, m)

# carpeta
carpeta = "matricesrandom"
os.makedirs(carpeta, exist_ok=True)

# archivo
nombre_archivo = os.path.join(carpeta, f"matriz_min_{n}x{m}.txt")

# guardar
with open(nombre_archivo, "w") as f:
    for fila in matriz:
        linea = " ".join(f"{x:.1f}" for x in fila)
        f.write(linea + "\n")

print(f"Matriz guardada en {nombre_archivo}")