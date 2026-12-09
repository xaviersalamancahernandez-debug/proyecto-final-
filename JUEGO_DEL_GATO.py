# PROYECTO FINAL - JUEGO DEL GATO
# Pensamiento Computacional

class Jugador:
    """Representa a un jugador del Gato."""

    def __init__(self, nombre, simbolo):
        self.nombre = nombre
        self.simbolo = simbolo
        self.victorias = 0                   #Aqui creamos una clase llamada "jugador"  que de campos tendra nombre, simbolo, victorias, derrotas, y empates
        self.empates = 0
        self.derrotas = 0                  

    def registrar_victoria(self):
        self.victorias += 1

    def registrar_empate(self):              #vamos a crear metodos para el jugador, que serviran para registrar el historial del jugador
        self.empates += 1

    def registrar_derrota(self):
        self.derrotas += 1

    def obtener_puntaje(self):
        return self.victorias * 3 + self.empates

#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

class Tablero:
    """Matriz 3x3 para el juego."""                          #creamos otra clase llamada tablero

    def __init__(self):
        self.matriz = [
            [" ", " ", " "],
            [" ", " ", " "],                                 # creamos una matriz 3x3 como el tablero del juego del gato
            [" ", " ", " "]
        ]

    def mostrar_tablero(self):
        # Muestra el tablero con casillas 1-9
        print()

        for i in range(3):
            fila_mostrar = []

            for j in range(3):
                if self.matriz[i][j] == " ":
                    fila_mostrar.append(str(1 + i * 3 + j))
                else:
                    fila_mostrar.append(self.matriz[i][j])

            print(f" {fila_mostrar[0]} | {fila_mostrar[1]} | {fila_mostrar[2]}")

            if i < 2:
                print("---+---+---")

#---------------------.-.--..--..-.--.-..--..--..-.--.-..-.-..--..-.-.--..-.-.-.-.-.-.-.-.-.-.-.-.-..-.-.--..-.-.-..-.-.-.-.-.-.-.-.-.-.--..-.-.-.-.-.--.-.

    def esta_lleno(self):
        for fila in self.matriz:
            for casilla in fila:
                if casilla == " ":
                    return False

        return True

#---------------------.-.--..--..-.--.-..--..--..-.--.-..-.-..--..-.-.--..-.-.-.-.-.-.-.-.-.-.-.-.-..-.-.--..-.-.-..-.-.-.-.-.-.-.-.-.-.--..-.-.-.-.-.--.-.

    def colocar_simbolo(self, fila, columna, simbolo):
        self.matriz[fila][columna] = simbolo

    def verificar_ganador(self, simbolo):
        # Revisar filas y columnas
        for i in range(3):

            if (self.matriz[i][0] == simbolo and
                self.matriz[i][1] == simbolo and
                self.matriz[i][2] == simbolo):
                return True

            if (self.matriz[0][i] == simbolo and
                self.matriz[1][i] == simbolo and
                self.matriz[2][i] == simbolo):
                return True

        # Revisar diagonal principal
        if (self.matriz[0][0] == simbolo and
            self.matriz[1][1] == simbolo and
            self.matriz[2][2] == simbolo):
            return True

        # Revisar diagonal secundaria
        if (self.matriz[0][2] == simbolo and
            self.matriz[1][1] == simbolo and
            self.matriz[2][0] == simbolo):
            return True

        return False

#---------------------.-.--..--..-.--.-..--..--..-.--.-..-.-..--..-.-.--..-.-.-.-.-.-.-.-.-.-.-.-.-..-.-.--..-.-.-..-.-.-.-.-.-.-.-.-.-.--..-.-.-.-.-.--.-.

# BUSQUEDA LINEAL

def busqueda_lineal(lista, valor_buscado):
    """Busca un valor dentro de una lista."""

    for elemento in lista:
        if elemento == valor_buscado:
            return True

    return False

# ORDENAMIENTO BURBUJA

def ordenamiento_burbuja(jugadores):
    """Ordena por puntaje de mayor a menor."""

    n = len(jugadores)

    for i in range(n):
        for j in range(0, n - i - 1):

            if jugadores[j].obtener_puntaje() < jugadores[j+1].obtener_puntaje():
                jugadores[j], jugadores[j+1] = jugadores[j+1], jugadores[j]

    return jugadores

# ORDENAMIENTO POR SELECCION

def ordenamiento_seleccion(jugadores):
    """Ordena por victorias de mayor a menor."""

    n = len(jugadores)

    for i in range(n):
        indice_max = i

        for j in range(i+1, n):

            if jugadores[j].victorias > jugadores[indice_max].victorias:
                indice_max = j

        jugadores[i], jugadores[indice_max] = jugadores[indice_max], jugadores[i]

    return jugadores

# ORDENAMIENTO POR INSERCION

def ordenamiento_insercion(jugadores):
    """Ordena por nombre alfabeticamente."""

    for i in range(1, len(jugadores)):

        actual = jugadores[i]
        j = i - 1

        while j >= 0 and jugadores[j].nombre > actual.nombre:
            jugadores[j+1] = jugadores[j]
            j -= 1

        jugadores[j+1] = actual

    return jugadores

#---------------------.-.--..--..-.--.-..--..--..-.--.-..-.-..--..-.-.--..-.-.-.-.-.-.-.-.-.-.-.-.-..-.-.--..-.-.-..-.-.-.-.-.-.-.-.-.-.--..-.-.-.-.-.--.-.

class Juego:

    def __init__(self):
        self.tablero = Tablero()
        self.jugadores = []
        self.casillas_ocupadas = []

    # --- AQUÍ ESTÁ EL CAMBIO 1: VALIDACIÓN DE NOMBRES CON .strip() ---
    def pedir_dato_valido(self, mensaje, nombre_prohibido=None):
        """Solicita un dato que no este vacio ni sea puros espacios, ni repetido."""
        # Simulacion de do-while: se ejecuta al menos una vez
        dato = ""

        while dato == "":
            dato = input(mensaje).strip()  # .strip() quita los espacios de los lados

            if dato == "":
                print("No puedes dejarlo vacio ni poner puros espacios. Intenta de nuevo.")
            elif len(dato) > 20:
                print("Nombre muy largo, maximo 20 caracteres.")
                dato = ""
            elif dato == nombre_prohibido:
                print("Ese nombre ya lo tiene el otro jugador, pon uno diferente.")
                dato = ""

        return dato

    def pedir_casilla(self, jugador):
        """Pide solo un numero del 1 al 9, como en la libreta."""
        # Simulacion de do-while: se ejecuta al menos una vez
        while True:
            casilla_texto = input(
                f"{jugador.nombre} ({jugador.simbolo}) - Elige casilla (1-9): "
            )

            if (casilla_texto == "1" or casilla_texto == "2" or
                casilla_texto == "3" or casilla_texto == "4" or
                casilla_texto == "5" or casilla_texto == "6" or
                casilla_texto == "7" or casilla_texto == "8" or
                casilla_texto == "9"):

                posicion = int(casilla_texto)

                # BUSQUEDA LINEAL
                if busqueda_lineal(self.casillas_ocupadas, posicion):
                    print("Esa casilla ya esta ocupada. Elige otra.")

                else:
                    self.casillas_ocupadas.append(posicion)

                    fila = (posicion - 1) // 3
                    columna = (posicion - 1) % 3

                    return fila, columna

            else:
                print("La casilla debe ser del 1 al 9.")

    def jugar_partida(self):

        self.tablero = Tablero()
        self.casillas_ocupadas = []

        turno = 0

        print("=== NUEVA PARTIDA ===")

        while True:

            jugador_actual = self.jugadores[turno % 2]

            self.tablero.mostrar_tablero()

            fila, columna = self.pedir_casilla(jugador_actual)

            self.tablero.colocar_simbolo(
                fila, columna, jugador_actual.simbolo
            )

            if self.tablero.verificar_ganador(jugador_actual.simbolo):

                self.tablero.mostrar_tablero()

                print(f"GANADOR: {jugador_actual.nombre}")

                jugador_actual.registrar_victoria()

                self.jugadores[(turno + 1) % 2].registrar_derrota()

                return

            elif self.tablero.esta_lleno():

                self.tablero.mostrar_tablero()

                print("EMPATE. Nadie gano.")

                for jugador in self.jugadores:
                    jugador.registrar_empate()

                return

            else:
                turno += 1

    def mostrar_estadisticas(self):

        print("--- ESTADISTICAS ---")
        print("1. Por puntaje (Burbuja)")
        print("2. Por victorias (Seleccion)")
        print("3. Por nombre (Insercion)")

        opcion = input("Elige (1-3): ")

        # Crear una copia de la lista original
        copia = []

        for jugador in self.jugadores:
            copia.append(jugador)

        if opcion == "1":
            ordenados = ordenamiento_burbuja(copia)

        elif opcion == "2":
            ordenados = ordenamiento_seleccion(copia)

        elif opcion == "3":
            ordenados = ordenamiento_insercion(copia)

        else:
            print("Opcion no valida.")
            return

        print("===== TABLA DE POSICIONES =====")

        for jugador in ordenados:

            print(
                f"{jugador.nombre} ({jugador.simbolo}) - "
                f"Puntaje: {jugador.obtener_puntaje()} | "
                f"Victorias: {jugador.victorias} | "
                f"Empates: {jugador.empates} | "
                f"Derrotas: {jugador.derrotas}"
            )

    def iniciar(self):

        print("=== JUEGO DEL GATO ===")

        # --- AQUÍ ESTÁ EL CAMBIO 2: EL SEGUNDO NOMBRE YA NO PUEDE SER IGUAL AL PRIMERO ---
        nombre1 = self.pedir_dato_valido("Nombre Jugador 1 (X): ")
        nombre2 = self.pedir_dato_valido("Nombre Jugador 2 (O): ", nombre_prohibido=nombre1)

        self.jugadores = [
            Jugador(nombre1, "X"),
            Jugador(nombre2, "O")
        ]

        while True:

            print("--- MENU ---")
            print("1. Jugar partida")
            print("2. Ver estadisticas ordenadas")
            print("3. Salir")

            opcion = input("Elige una opcion: ")

            if opcion == "1":
                self.jugar_partida()

            elif opcion == "2":
                self.mostrar_estadisticas()

            elif opcion == "3":
                print("Gracias por jugar!")
                break

            else:
                print("Opcion no valida.")

if __name__ == "__main__":

    juego = Juego()
    juego.iniciar()