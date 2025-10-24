# =================== MODELO ===================
class Usuario:

    def __init__(self, nombre):
        self.nombre = nombre
        self.palabras_encontradas = []
    
    def agregar_palabra(self, palabra: str) -> None:
        if palabra not in self.palabras_encontradas:
            self.palabras_encontradas.append(palabra)

    def mostrar_progreso(self) -> str:
        print(f"\n{self.nombre}, has encontrado {len(self.palabras_encontradas)} palabras: {', '.join(self.palabras_encontradas)}")
# =================== CONTROLADOR ===================

def buscar_palabra(sopa, usuario) -> None:
    print("\nIngresa las coordenadas de la palabra encontrada (fila inicial, columna inicial, fila final y columna final). Ejemplo: 2 3 2 7")
    try:
        fila_ini, col_ini, fila_fin, col_fin = map(int, input("Coordenadas: ").split()) #Con el .split pasamos la cadena a lista y con el map nos quedan como int independientes
        for palabra in sopa.palabras:
            if verificar_coordenadas(sopa, palabra, fila_ini, col_ini, fila_fin, col_fin):
                usuario.agregar_palabra(palabra)
                return palabra
    except ValueError:
        print("Entrada inválida. Ingresa cuatro números separados por espacios.")
    return None

# =================== VISTA ===================

def verificar_coordenadas(sopa, palabra: str, fila_ini: int, col_ini: int, fila_fin: int, col_fin: int) -> bool:
    tablero: str = sopa.obtener_tablero()
    filas: int = len(tablero)
    columnas: int = len(tablero[0])
    
    if not (0 <= fila_ini < filas and 0 <= fila_fin < filas and 0 <= col_ini < columnas and 0 <= col_fin < columnas):
        return False
    
    palabra_obtenida = ""
    if fila_ini == fila_fin:  # Horizontal (soporta ambas direcciones)
        inicio, fin = sorted([col_ini, col_fin])
        palabra_obtenida = "".join([tablero[fila_ini][c] for c in range(inicio, fin + 1)])
        if col_ini > col_fin: # Invertir si es de derecha a izquierda
            palabra_obtenida = palabra_obtenida[::-1]  # Invertir si es de derecha a izquierda
    elif col_ini == col_fin:  # Vertical (soporta ambas direcciones)
        inicio, fin = sorted([fila_ini, fila_fin])
        palabra_obtenida = "".join([tablero[f][col_ini] for f in range(inicio, fin + 1)])
        if fila_ini > fila_fin:
            palabra_obtenida = palabra_obtenida[::-1]  # Invertir si es de abajo hacia arriba
    elif abs(fila_fin - fila_ini) == abs(col_fin - col_ini):  # Diagonal # abs = valor abosulto
        paso_fila = 1 if fila_fin > fila_ini else -1
        paso_col = 1 if col_fin > col_ini else -1
        palabra_obtenida = "".join(tablero[fila_ini + i * paso_fila][col_ini + i * paso_col] for i in range(abs(fila_fin - fila_ini) + 1))
    
    return palabra_obtenida == palabra