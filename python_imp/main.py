import sys
import time

# Simulando los imports de tus propios módulos
from imagen import Imagen
from fuerza_bruta import encontrarSeamFuerzaBruta
from backtracking import encontrarSeamBacktracking
from programacion_dinamica import encontrarSeamPD
# Lee una matriz de energía desde un archivo de texto.
# Formato esperado:
#   filas columnas
#   e00 e01 e02 ...
#   e10 e11 e12 ...
#   ...
def leerMatrizEnergia(ruta):
    try:
        with open(ruta, 'r') as archivo:
            # En C++, el operador >> lee ignorando los espacios/saltos de línea.
            # En Python, split() logra el mismo comportamiento.
            tokens = archivo.read().split()
            
            if not tokens:
                raise RuntimeError(f"No se pudo abrir: {ruta}")
                
            filas = int(tokens[0])
            columnas = int(tokens[1])
            
            energia = [[0.0 for _ in range(columnas)] for _ in range(filas)]
            
            idx = 2
            for f in range(filas):
                for c in range(columnas):
                    energia[f][c] = float(tokens[idx])
                    idx += 1
                    
            return energia
    except FileNotFoundError:
        raise RuntimeError(f"No se pudo abrir: {ruta}")

# Ejecuta el algoritmo seleccionado y devuelve el seam encontrado
def ejecutarAlgoritmo(energia, algoritmo):
    if algoritmo == "fb": return encontrarSeamFuerzaBruta(energia)
    if algoritmo == "bt": return encontrarSeamBacktracking(energia)
    if algoritmo == "pd": return encontrarSeamPD(energia)
    raise RuntimeError(f"Algoritmo desconocido: {algoritmo}. Usar fb, bt o pd.")

def imprimirMatriz(matriz):
    for fila in matriz:
        for val in fila:
            print(f"{val}\t", end="")
        print()

def imprimirSeam(seam, energia):
    print("Seam encontrado: ", end="")
    total = 0.0
    for f in range(len(seam)):
        print(f"({f},{seam[f]}) ", end="")
        total += energia[f][seam[f]]
    print(f"\nEnergía total: {total}")

def modoNumerico(rutaEntrada, algoritmo):
    energia = leerMatrizEnergia(rutaEntrada)

    print("Matriz de energía:")
    #imprimirMatriz(energia)
    print("\n", end="")

    # CONTADOR

    start = time.time()
    seam = ejecutarAlgoritmo(energia, algoritmo)

    end = time.time()
    imprimirSeam(seam, energia)
    print("Tiempo de ejecucion: " + str(end-start))


    rutaSalida = f"output/numericos/seam_{algoritmo}.txt"
    try:
        with open(rutaSalida, 'w') as salida:
            for f in range(len(seam)):
                salida.write(f"fila {f} -> columna {seam[f]}\n")
            print(f"Resultado guardado en {rutaSalida}")
    except Exception:
        pass # Replicando el comportamiento de if (salida.is_open())

def modoImagen(rutaImagen, algoritmo, iteraciones):
    img = Imagen(rutaImagen)
    print(f"Imagen cargada: {img.ancho()}x{img.alto()} px")

    for i in range(iteraciones):
        seam = ejecutarAlgoritmo(img.obtenerMatrizEnergia(), algoritmo)
        img.eliminarSeam(seam)

        if (i + 1) % 10 == 0 or i == iteraciones - 1:
            print(f"Iteración {i + 1}/{iteraciones} - Ancho actual: {img.ancho()} px")

    rutaSalida = f"output/imagenes/resultado_{algoritmo}.png"
    img.guardar(rutaSalida)
    print(f"Imagen guardada en {rutaSalida}")

def imprimirUso():
    print("Uso:\n"
          "  Modo numérico: ./seam --numerico <archivo> --algoritmo <fb|bt|pd>\n"
          "  Modo imagen:   ./seam --imagen <archivo> --algoritmo <fb|bt|pd> --iteraciones <N>\n\n"
          "Ejemplos:\n"
          "  ./seam --numerico input/ejemplo.txt --algoritmo pd\n"
          "  ./seam --imagen img/foto.jpg --algoritmo pd --iteraciones 50")

def main():
    if len(sys.argv) < 2:
        imprimirUso()
        return 1

    modo = ""
    rutaArchivo = ""
    algoritmo = "pd"
    iteraciones = 1

    i = 1
    while i < len(sys.argv):
        arg = sys.argv[i]
        if arg == "--numerico" and i + 1 < len(sys.argv):
            modo = "numerico"
            i += 1
            rutaArchivo = sys.argv[i]
        elif arg == "--imagen" and i + 1 < len(sys.argv):
            modo = "imagen"
            i += 1
            rutaArchivo = sys.argv[i]
        elif arg == "--algoritmo" and i + 1 < len(sys.argv):
            i += 1
            algoritmo = sys.argv[i]
        elif arg == "--iteraciones" and i + 1 < len(sys.argv):
            i += 1
            iteraciones = int(sys.argv[i])
        elif arg in ("--ayuda", "--help"):
            imprimirUso()
            return 0
        i += 1

    try:
        if modo == "numerico":
            modoNumerico(rutaArchivo, algoritmo)
        elif modo == "imagen":
            modoImagen(rutaArchivo, algoritmo, iteraciones)
        else:
            imprimirUso()
            return 1
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    return 0

if __name__ == "__main__":
    sys.exit(main())