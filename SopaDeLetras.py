import random
import string

# =================== MODELO ===================
class SopaDeLetras:
    tamaño: int
    palabras: list

    def __init__(self, tamaño: int, palabras: list[str]):
        self._tamaño = tamaño  #Lo definimos como atributo privado para que no lo cambien
        self._palabras: list[str] = self.seleccionar_palabras(palabras, tamaño) #Lo definimos como atributo privado para que no lo cambien
        self._tablero = [[' ' for i in range(tamaño)] for i in range(tamaño)] #Lo definimos como atributo privado para que no lo cambien
        self.colocar_palabras()
        self.rellenar_espacios()

    @property
    def tamaño(self) -> None:
        return self._tamaño
    
    @property
    def palabras(self) -> list[str]:
        return self._palabras
    
    @staticmethod
    def definir_num_palabras(tamaño: int) -> int:
        niveles: dict = {10: 3, 14: 4, 20: 5, 30: 3}
        return niveles.get(tamaño, 3) #.get para que si hay un error por defecto devuelva tres palabras a buscar.
    
    def seleccionar_palabras(self, palabras_disponibles: list[str], tamaño: int) -> list[str]:
        max_longitud: dict = {10: 10, 14: 14, 20: 20, 30: 30}.get(tamaño, tamaño)
        palabras_filtradas = [p for p in palabras_disponibles if len(p) <= max_longitud]
        return random.sample(palabras_filtradas, min(len(palabras_filtradas), self.definir_num_palabras(tamaño))) #Devuelve una lista con el número de palabras establecido, intentando siempre el máximo pero pudiendo coger siempre el mínimo para evitar errores

    def colocar_palabras(self) -> None:
        direcciones = [
            (0, 1),   #Derecha
            (0, -1),  #Izquierda
            (1, 0),   #Abajo
            (-1, 0),  #Arriba
            (1, 1),   #Diagonal abajo-derecha
            (-1, -1), #Diagonal arriba-izquierda
            (1, -1),  #Diagonal abajo-izquierda
            (-1, 1)   #Diagonal arriba-derecha
        ]

        palabras_no_colocadas = []  # Lista para depuración y evitar duplicados
        for palabra in self._palabras:
            palabra_colocada = False

            # Intentar todas las posiciones y direcciones antes de rendirse
            intentos_maximos = self._tamaño ** 2  # Intentar cada celda una vez
            intentos = 0

            while not palabra_colocada and intentos < intentos_maximos:
                fila = random.randint(0, self._tamaño - 1)
                columna = random.randint(0, self._tamaño - 1)
                direccion = random.choice(direcciones)
                if self.puede_colocar(palabra, fila, columna, direccion):
                    self.insertar_palabra(palabra, fila, columna, direccion)
                    palabra_colocada = True
                intentos += 1
                
            if not palabra_colocada:
                palabras_no_colocadas.append(palabra)

    def puede_colocar(self, palabra: str, fila: int, columna: int, direccion: tuple[int, int]) -> bool:
        incremento_fila, incremento_columna = direccion #Decimos hacia donde irá la palabra
        ultima_fila = fila + (len(palabra) - 1) * incremento_fila
        ultima_columna = columna + (len(palabra) - 1) * incremento_columna

        if not (0 <= ultima_fila < self._tamaño and 0 <= ultima_columna < self._tamaño): # Validar si la palabra cabe dentro de los límites
            return False
        
        for i in range(len(palabra)):
            nueva_fila = fila + i * incremento_fila
            nueva_columna = columna + i * incremento_columna
            celda_actual = self._tablero[nueva_fila][nueva_columna]
                     
            if celda_actual != ' ' and celda_actual != palabra[i]: # Si la celda no está vacía y no coincide con la letra, no se puede colocar
                return False
            
        return True

    
    def insertar_palabra(self, palabra: str, fila: int, columna: int, direccion: tuple[int, int]) -> None:
        incremento_fila, incremento_columna = direccion 
        for i, letra in enumerate(palabra):
            nueva_fila = fila + i * incremento_fila
            nueva_columna = columna + i * incremento_columna
            self._tablero[nueva_fila][nueva_columna] = letra

    def rellenar_espacios(self) -> None:
        for fila in range(self._tamaño):
            for columna in range(self._tamaño):
                if self._tablero[fila][columna] == ' ':
                    self._tablero[fila][columna] = random.choice(string.ascii_uppercase)

    def obtener_tablero(self) ->None:
        return(self._tablero)
    
# =================== VISTA ===================
def mostrar_sopa(sopa: SopaDeLetras) -> str:
    print("\nSOPA DE LETRAS:\n")
    col: int = 0
    for fila in sopa.obtener_tablero():
        if col == 0:
            print("    ", col, end="")
        elif col > 9:
            print("", col, end="")
        else:
            print(" ", col, end="")
        col+= 1
    fil: int = -1
    print("\n")
    for fila in sopa.obtener_tablero():
        fil+= 1
        if fil < 10: 
            print(fil,"  ",'  '.join(fila))
        else:
            print(fil," ",'  '.join(fila))
    print("\n")

def mostrar_palabras(sopa: SopaDeLetras):
    print("\nPalabras a buscar: ")
    print(", ".join(sopa.palabras))

# =================== CONTROLADOR ===================
def elegir_dificultad() -> int:
    opciones: list[int] = [10, 14, 20, 30]
    print("Selecciona un nivel de dificultad:")
    print("1. Fácil")
    print("2. Medio")
    print("3. Difícil")
    print("4. Extremo")
    
    try:
        opcion = int(input("Elige una opción (1-4): "))
        if 1 <= opcion <= 4:
            return opciones[opcion - 1]
        else:
            print("Opción incorrecta")
            return elegir_dificultad()
    except ValueError:
        print("Entrada no válida. Introduce un número entre 1 y 4.")
        return elegir_dificultad()