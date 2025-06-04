import time
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from domain.problem_parser import LightsoutProblemParser
from domain.domain_lightsout import LightsoutDomain

import numpy as np
import galois  # Biblioteca para aritmética en cuerpos finitos como GF(2)

class LightsoutLinearAlgebra:
    def __init__(self, filas, columnas, estado_inicial, estado_objetivo):
        # Inicializamos el tamaño del tablero
        self.filas = filas
        self.columnas = columnas
        self.n = filas * columnas  # Número total de celdas

        # Guardamos los estados inicial y objetivo
        self.estado_inicial = estado_inicial
        self.estado_objetivo = estado_objetivo

        # Definimos el cuerpo finito GF(2) para las sumas y multiplicaciones en módulo 2
        self.GF2 = galois.GF(2)
        self.A = self._construir_matriz_adyacencia()    #Creamos la matriz A de adyacencia de tamaño NxM que modela el efecto de cada pulsación

    # Función auxiliar para convertir coordenadas 2D a índice en lista
    def _indice(self, i, j):
        return i * self.columnas + j

    # Construcción de matriz A en GF(2) de tamaño NxM
    def _construir_matriz_adyacencia(self):
        A = np.zeros((self.n, self.n), dtype=int)  # Creamos matriz A en base entera
        for i in range(self.filas):
            for j in range(self.columnas):
                idx = self._indice(i, j)
                A[idx, idx] = 1  # Pulsar una celda afecta a ella misma
                for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:  # Vecinos arriba, abajo, izquierda y derecha
                    ni, nj = i + di, j + dj
                    if 0 <= ni < self.filas and 0 <= nj < self.columnas:
                        nidx = self._indice(ni, nj)
                        A[idx, nidx] = 1  # Relación de adyacencia de la celda con la celda vecina
        return self.GF2(A)  # Convertimos la matriz a elementos de GF(2)

    # Eliminación Gaussiana en GF(2)
    def _gauss_jordan(self, Ab):
        """
        Aplica eliminación Gauss-Jordan en GF(2) sobre matriz aumentada Ab = [A|b].
        Devuelve la matriz en forma escalonada reducida (RREF) y la lista de pivotes.
        """
        m, n = Ab.shape
        rref = Ab.copy()
        pivots = []
        row = 0

        for col in range(n - 1):  # Excluimos la última columna (términos independientes)
            pivot_row = None
            for i in range(row, m):
                if rref[i, col] == self.GF2(1):
                    pivot_row = i
                    break
            if pivot_row is None:
                continue

            # Intercambiamos filas si encontramos pivote más abajo
            if pivot_row != row:
                rref[[row, pivot_row]] = rref[[pivot_row, row]]

            pivots.append(col)

            # Eliminamos los unos en la columna para otras filas (XOR)
            for i in range(m):
                if i != row and rref[i, col] == self.GF2(1):
                    rref[i] = rref[i] + rref[row]  # XOR (suma módulo 2)

            row += 1

        return rref, pivots

    # Preparamos el sistema Ax = b y resolvemos
    def resolver(self):
        start_time = time.time()

        # Vectorizamos la resta entre los estados (b = vec(B_objetivo - B0) mod 2)
        b = self.GF2((np.array(self.estado_objetivo) - np.array(self.estado_inicial)) % 2)

        # Resolvemos el sistema lineal en GF(2)
        solucion_vector = self._resolver_con_minima_norma(self.A, b)

        if solucion_vector is None:
            return None, 0, time.time() - start_time

        # Reconstruimos la solución como lista de índices a pulsar
        solucion = [i for i in range(self.n) if solucion_vector[i] == self.GF2(1)]

        # Imprimimos la solución
        if solucion:
            print(f"Tiempo de ejecución: {tiempo:.4f} segundos")
            # En este caso, hemos optado por mostrar las celdas concretas a pulsar al poderse realizar tableros hasta 15 x 15 eficientemente
            # por lo tanto puede ser algo complicado de entender en tableros grandes. Así que mostrará unicamente las celdas a pulsar.
            print(f"Celdas a pulsar: {solucion}")
            # Cantidad de celdas que se han pulsado
            print(f"Número de pulsaciones: {pulsaciones}")
        else:
            print(f"No se encontró solución después de {pulsaciones} pulsaciones")

        return solucion, len(solucion), time.time() - start_time

    # Resolución con mínima norma L0 si el sistema es indeterminado
    # Norma L0 =  cantidad de elementos no nulos en un vector, es decir en este caso, el número de entradas en el vector que valen 1 (las que se deben pulsar)
    def _resolver_con_minima_norma(self, A, b):
        A_aug = self.GF2(np.hstack([A, b.reshape(-1, 1)]))  # Creamos matriz aumentada Ab = [A|b]
        rref, pivots = self._gauss_jordan(A_aug)   #Le aplicamos Gauss-Jordan

        # Verificamos si el sistema es consistente
        if not self._sistema_consistente(rref, pivots):
            return None

        # Si el sistema tiene solución única
        if len(pivots) == A.shape[1]:
            return self._solucion_unica(rref)

        # Si hay múltiples soluciones, buscamos la que tenga menos celdas pulsadas (mínima norma-L0)
        return self._buscar_solucion_minima(rref, pivots)

    # Verificación de consistencia: detecta filas [0 ... 0 | 1 ]
    def _sistema_consistente(self, rref, pivots):
        m, n = rref.shape
        for i in range(m):
            if all(rref[i, j] == 0 for j in range(n - 1)) and rref[i, -1] == 1:
                return False  # Fila inconsistente
        return True

    # En el caso de ser un sistema determinado obtenemos la solución única x
    def _solucion_unica(self, rref):
        return rref[:, -1]  # La última columna es el vector solución (ya que ya se ha despejado todo)

    # Realizamos una búsqueda sobre variables libres para minimizar norma-L0 (menor número de pulsaciones)
    # del sistema lineal binario (sobre GF(2), cuando hay infinitas soluciones (es decir, el sistema es compatible pero indeterminado)
    def _buscar_solucion_minima(self, rref, pivots):
        n_vars = rref.shape[1] - 1 # Número total de variables (sin contar la columna del término independiente).
        libres = [j for j in range(n_vars) if j not in pivots]  # Variables libres (sin un pivote, por lo que pueden tomar cualquier valor)

        # Se inicializa la mejor solución como nula y la cantidad de pulsaciones a un valor mayor que el máximo posible.
        min_sol = None
        min_norma = n_vars + 1

        from itertools import product
        for valores in product([0, 1], repeat=len(libres)):  # Todos los posibles valores binarios (0 ó 1) para las variables libres.
            x = self.GF2.Zeros(n_vars)      # Inicializamos el vector de solución con ceros
            for var, val in zip(libres, valores):   # Añadimos los valores actuales de las variables libres.
                x[var] = val

            for i, piv in enumerate(pivots):
                suma = self.GF2(0)
                for j in range(piv + 1, n_vars):
                    suma += rref[i, j] * x[j]
                x[piv] = rref[i, -1] + suma  # Sustitución hacia atrás 

            norma = int(np.sum(x))      # Calcula cuántas celdas se deben pulsar (número de unos en X)
            if norma < min_norma:       # Se queda con la solución de menor norma L0
                min_norma = norma
                min_sol = x.copy()

        return min_sol

    # Verificación de la solución obtenida mediante simulación del tablero con la solución encontrada
    def _verificar_solucion(self, solucion):
        tablero_simulado = np.array(self.estado_inicial.copy(), dtype=int)
        pulsar = LightsoutDomain(self.filas, self.columnas)
        for celda in solucion:
            tablero_simulado = pulsar.pulsar(celda, tablero_simulado)
        return np.array_equal(tablero_simulado, self.estado_objetivo)

if __name__ == "__main__":
    filas = 16
    columnas = 16
    estado_inicial = [0] * (filas * columnas)
    estado_objetivo = [1] * (filas * columnas)

    solver = LightsoutLinearAlgebra(filas, columnas, estado_inicial, estado_objetivo)
    solucion, pulsaciones, tiempo = solver.resolver()
