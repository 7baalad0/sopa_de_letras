from Usuario import Usuario, buscar_palabra
from SopaDeLetras import SopaDeLetras, mostrar_sopa, mostrar_palabras, elegir_dificultad

# =================== CONTROLADOR ===================
class Main:
    def __init__(self):
        self.usuario = None
        self.sopa = None
    
    def revancha(self) -> None:
        if len(self.usuario.palabras_encontradas) == len(self.sopa.palabras):
            respuesta = ""
            while respuesta not in ["s", "n"]:
                respuesta = input("¿Quieres jugar otra partida? (s/n) ").strip().lower() #Quitamos los espacios sobrantes con .strip y lo pasamos a minúsculas con .lower para evitar errores
                if respuesta == "s":
                    self.iniciar_juego()
                elif respuesta == "n":
                    print("\nVale, hasta la próxima.\n")
                else:
                    print("\nRespuesta no válida. Intenta de nuevo.\n")     

    def iniciar_juego(self) -> None:
        nombre = input("\nIngresa tu nombre: ").strip() #Quitamos los espacios sobrantes para que quede bien a la hora de imprimir el nombre
        self.usuario = Usuario(nombre)
        tamaño = elegir_dificultad()
        palabras_disponibles = ["CONSTANTE", "SUPERVIVENCIA", "PRIMERAMENTE", "ARQUITECTURA", "PERFECTIBLE", "ANALISIS", "CIENTIFICO", "EXPERIENCIA", "ALIMENTACION", "MISTERIOSO", "EXTRAORDINARIO", "IMPRESIONANTE", "ENTREVISTA", "VELOCIDAD", "INCREIBLE", "DEFINITIVO", "RECONOCER", "INFLUENCIA", "EXCITANTE", "TELEVISOR", "ESPECTACULAR", "APRECIACION", "DISTRIBUCION", "ESQUIVADO", "COMPORTAMIENTO", "EFECTIVO", "INTELIGENCIA", "CONFLICTO", "HERMETICO", "INCONSCIENTE", "CONSTITUCION", "DESAFIO", "SEGURIDAD", "FENOMENO", "RECUPERACION", "DESTINO", "SUPERACION", "ESTADISTICO", "MEDICINAL", "ESCRITURA", "CUBIERTA", "LIBERACION", "CREATIVO", "SOLICITUD", "ESPECIALIDAD", "ELABORACION", "NEGOCIO", "HABILIDAD", "AUTOMATICA", "PALEONTOLOGIA", "QUIMICA", "AROMATICA", "FILOSOFIA", "FRUSTRACION", "COMPLICADO", "DIFICULTAD", "RECONOCIMIENTO", "REHABILITACION", "PREDICCION", "EXCESO", "SUPUESTO", "CULTURAL", "FINANCIERA", "PARADIGMA", "ANALITICA", "SENSORIAL", "RECONOCER", "DISPOSICION", "REGULAR", "VERDADERO", "DESARROLLO", "CAUSALIDAD", "VEGETAL", "MATERIALIZACION", "PREDOMINANTE", "INVENCIBLE", "RENOVACION", "COMUNIDAD", "REDONDEZ", "COMPLICIDAD", "EXTRAORDINARIO", "FUTURO", "PELICULA", "MAESTRIA", "CONCEPTO", "FUNDAMENTAL", "TECNOLOGIA", "COMUNICACION", "DIVERSION", "ESTUDIO", "ANTECEDENTE", "INFLUENCIAR", "TRANSICION", "INCIDENTE", "DISTRIBUCION", "DETERMINACION", "COMPLEJIDAD", "ESTABILIDAD", "DIALOGO", "CONSISTENCIA", "DEFINICION", "REPRESENTACION", "ACELERACION", "CAPACITACION", "UNIVERSO", "PREDICION", "CONCRETO", "REALIDAD", "AUTOMOVIL", "DECISION", "EXIGENTE", "TURISMO", "EXPOSICION", "ESTANDAR", "SENSORIAL", "IMAGINACION", "INTUICION", "CONFORTABLE", "DESEMPENO", "ACELERADO", "DETERMINADO", "CULTURA", "ORGANIZACION", "CONTRADICCION", "PERSEVERANCIA", "DEFENSOR", "FUNDAMENTOS", "ACUERDO", "ESTADO", "ECONOMIA", "GRADUACION", "ACUERDO", "INDEFINIDO", "EXITO", "ANALITICA", "INNOVACION", "GIRATORIA", "DIFICIL", "COORDINACION", "ESTIMULO", "ESCRITURA", "CONCIENCIA", "DESESPERACION", "ESTATISTICA", "REDUNDANTE", "GROTESCO", "EXPLICACION", "DETERMINAR", "VERDADERO", "SINTESIS", "OPINION", "COMPOSICION", "IMAGINAR", "EXCELENTE", "REINVENTAR", "MOVIMIENTO", "DINAMICA", "CREACION", "PENSAMIENTO", "RESULTADO", "NIKE", "COCACOLA", "APPLE", "MICROSOFT", "TESLA", "MARVEL", "LEONARDO", "BRADPITT", "MESSI", "PEPSI", "FERRARI", "SUPERMAN", "BATMAN", "IRONMAN", "SPIDERMAN", "CHARLIEX", "PELE", "POKEMON", "MARIO", "ZELDA", "SONIC", "FIFA", "CALLOFDUTY", "MINECRAFT", "TETRIS", "GTA", "HALO", "RAPIDFIRE", "FORZA", "REDDEAD", "ASSASSINS", "LASTOFUS", "UNCHARTED", "APPLE", "STARWARS", "COCA", "COKE", "NIKE", "PUMA", "ADIDAS", "KANYEWEST", "ELONMUSK", "DISNEY", "NETFLIX", "PELE", "CR7", "MESSI", "BAYONETTA", "MONSTERHUNTER", "DOOM", "FINALFANTASY", "HALFLIFE", "RAPIDFIRE", "AMAZON", "UBISOFT", "NINTENDO", "ROGERFEDERER", "NADAL", "DWAYNE", "OPRAH", "LIONEL", "BILLGATES", "MICHAELJACKSON", "LEBRONJAMES", "SPIDERMAN", "IRONMAN", "BATMAN", "CAPTAINAMERICA", "THOR", "BLACKWIDOW", "HULK", "PIKACHU", "CHARIZARD", "BULBASAUR", "SQUIRTLE", "EEVEE", "JIGGLYPUFF", "MEWTWO", "GENGAR"]
        self.sopa = SopaDeLetras(tamaño, palabras_disponibles)
        
        mostrar_palabras(self.sopa)
        mostrar_sopa(self.sopa)
        
        intentos_restantes = len(self.sopa.palabras)
        while intentos_restantes > 0:
            palabra = buscar_palabra(self.sopa, self.usuario)

            if palabra:
                print(f"\n¡Bien hecho {self.usuario.nombre}! Has encontrado: {palabra}")

                # Mostrar palabras restantes antes del tablero
                palabras_restantes = [p for p in self.sopa.palabras if p not in self.usuario.palabras_encontradas]
                print("\nPalabras restantes por encontrar:", ", ".join(palabras_restantes))
                mostrar_sopa(self.sopa)  # Imprimir el tablero
                self.usuario.mostrar_progreso()  # Ahora el progreso aparece después del tablero
            else:
                print("\nNo encontraste ninguna palabra. Inténtalo de nuevo.")

            intentos_restantes = len(self.sopa.palabras) - len(self.usuario.palabras_encontradas)

        print(f"\n¡Felicidades {self.usuario.nombre}! Has encontrado todas las palabras.\n")
        self.revancha()
# =================== VISTA ===================
if __name__ == "__main__":
    juego = Main()
    juego.iniciar_juego()