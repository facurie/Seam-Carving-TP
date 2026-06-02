def generar_peor_caso_bt(n, m, nombre_archivo="trampa_bt.txt"):
    """
    Genera el peor caso para Backtracking: 
    Ceros en casi toda la matriz, valores altísimos y decrecientes en la última fila.
    """
    with open(nombre_archivo, 'w') as f:
        # Cabecera con dimensiones
        f.write(f"{n} {m}\n")
        
        # Todas las filas (menos la última) llenas de ceros
        linea_ceros = " ".join(["0.0"] * m) + "\n"
        for _ in range(n - 1):
            f.write(linea_ceros)
        
        # Última fila: valores decrecientes para engañar a la poda. 
        # Arranca en un número alto (m * 10) y va bajando.
        ultima_fila = [str(float(m * 10 - j)) for j in range(m)]
        f.write(" ".join(ultima_fila) + "\n")
        
    print(f"\n¡Listo! Matriz trampa guardada en '{nombre_archivo}'")

def main():
    print("=== Generador de Peor Caso (Trampa Backtracking) ===")
    try:
        # Pedimos los inputs al usuario
        n = int(input("Ingresá la cantidad de filas (N): "))
        m = int(input("Ingresá la cantidad de columnas (M): "))
        
        if n <= 0 or m <= 0:
            print(" Error: Las dimensiones tienen que ser mayores a 0.")
            return

        # Generamos el archivo automáticamente
        nombre = f"trampa_bt_{n}x{m}.txt"
        generar_peor_caso_bt(n, m, nombre)
            
    except ValueError:
        print("Error: Tenés que ingresar números enteros para las filas y columnas.")

if __name__ == "__main__":
    main()