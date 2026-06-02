import math
from PIL import Image

class Imagen:
    def __init__(self, ruta=None):
        self._ancho = 0
        self._alto = 0
        self._pixeles = []
        
        if ruta is not None:
            self.cargar(ruta)

    def cargar(self, ruta):
        try:
            # Reemplazamos stbi_load por Pillow para abrir la imagen
            img = Image.open(ruta).convert('RGB')
            self._ancho, self._alto = img.size
            datos = img.load()
            
            # Inicializamos _pixeles como una matriz 2D de listas de 3 elementos (RGB)
            self._pixeles = []
            for f in range(self._alto):
                fila = []
                for c in range(self._ancho):
                    r, g, b = datos[c, f]
                    fila.append([r, g, b])
                self._pixeles.append(fila)
                
        except Exception:
            raise RuntimeError(f"No se pudo cargar la imagen: {ruta}")

    def guardar(self, ruta):
        if self.estaVacia():
            raise RuntimeError("La imagen está vacía.")
            
        img = Image.new('RGB', (self._ancho, self._alto))
        datos = img.load()
        
        for f in range(self._alto):
            for c in range(self._ancho):
                r, g, b = self._pixeles[f][c]
                datos[c, f] = (int(r), int(g), int(b))
                
        # Detectar formato por extensión
        ext = ruta.split('.')[-1].lower()
        if ext not in ["png", "jpg", "jpeg", "bmp"]:
            raise RuntimeError(f"Formato no soportado: {ext}. Usar .png, .jpg o .bmp")

        try:
            # Manejamos el guardado dependiendo del formato que soporte Pillow
            img.save(ruta)
        except Exception:
            raise RuntimeError(f"No se pudo guardar la imagen en: {ruta}")

    def ancho(self):
        return self._ancho

    def alto(self):
        return self._alto

    def estaVacia(self):
        return self._ancho == 0 or self._alto == 0

    def calcularEnergiaPixel(self, fila, col):
        # Función lambda/interna equivalente a la de C++
        def pixel(f, c):
            f = max(0, min(self._alto - 1, f))
            c = max(0, min(self._ancho - 1, c))
            return self._pixeles[f][c]

        energia = 0.0
        for canal in range(3):
            dx = float(pixel(fila, col + 1)[canal]) - float(pixel(fila, col - 1)[canal])
            dy = float(pixel(fila + 1, col)[canal]) - float(pixel(fila - 1, col)[canal])
            energia += dx * dx + dy * dy
            
        return math.sqrt(energia)

    def obtenerMatrizEnergia(self):
        energia = [[0.0 for _ in range(self._ancho)] for _ in range(self._alto)]
        for f in range(self._alto):
            for c in range(self._ancho):
                energia[f][c] = self.calcularEnergiaPixel(f, c)
        return energia

    def eliminarSeam(self, seam):
        if len(seam) != self._alto:
            raise RuntimeError("El seam debe tener exactamente una entrada por fila.")

        for f in range(self._alto):
            col = seam[f]
            # En C++ se usaba erase, en Python usamos del para eliminar el elemento en ese índice
            del self._pixeles[f][col]
            
        self._ancho -= 1