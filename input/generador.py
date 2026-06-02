import numpy as np

media = 5.0
desvio = 2.0

cantidad = int(input("¿Cuántas matrices querés generar? "))

for k in range(cantidad):
    print(f"\nMatriz {k+1}")
    m = int(input("Filas (m): "))
    n = int(input("Columnas (n): "))
    
    nombre_archivo = f"matriz_{m}x{n}.txt"
    
    print(f"Generando matriz {m}x{n}...")

    with open(nombre_archivo, "w") as f:
        for _ in range(m):
            fila = np.random.normal(media, desvio, n)
            
            # Reemplazar negativos hasta que todos sean positivos
            while np.any(fila <= 0):
                negativos = fila <= 0
                fila[negativos] = np.random.normal(media, desvio, np.sum(negativos))
            
            linea = " ".join(f"{x:.1f}" for x in fila)
            f.write(linea + "\n")

    print(f"Guardada en {nombre_archivo}")

print("\nProceso finalizado.")