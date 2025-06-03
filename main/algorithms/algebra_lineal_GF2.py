import time
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from domain.problem_parser import LightsoutProblemParser
from domain.domain_lightsout import LightsoutDomain

import numpy as np
import galois  # Biblioteca para aritmética en cuerpos finitos

class LightsoutLinearAlgebra:
    def __init__(self, filas, columnas, estado_inicial, estado_objetivo):
        self.filas = filas
        self.columnas = columnas
        self.n = filas * columnas
        self.estado_inicial = estado_inicial
        self.estado_objetivo = estado_objetivo
        self.GF2 = galois.GF(2)         # Inicializamos la dimensión del tablero a un cuerpo finito de dos valores
        self.A = self._construir_matriz_adyacencia()    #Creamos la matriz A de adyacencia de tamaño NxM \times NM$ que modela el efecto de cada pulsación

    def _indice(self, i, j):
        return i * self.columnas + j

    def _construir_matriz_adyacencia(self):
        A = np.zeros((self.n, self.n), dtype=int)
        for i in range(self.filas):
            for j in range(self.columnas):
                idx = self._indice(i, j)
                A[idx, idx] = 1
                for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    ni, nj = i + di, j + dj
                    if 0 <= ni < self.filas and 0 <= nj < self.columnas:
                        nidx = self._indice(ni, nj)
                        A[idx, nidx] = 1
        return self.GF2(A)

    def _gauss_jordan(self, Ab):
        """
        Elimina Gauss-Jordan en GF(2), devuelve matriz reducida y lista de pivotes.
        """
        m, n = Ab.shape
        rref = Ab.copy()
        pivots = []
        row = 0

        for col in range(n - 1):  # Excluimos la columna aumentada
            pivot_row = None
            for i in range(row, m):
                if rref[i, col] == self.GF2(1):
                    pivot_row = i
                    break
            if pivot_row is None:
                continue

            if pivot_row != row:
                rref[[row, pivot_row]] = rref[[pivot_row, row]]

            pivots.append(col)

            for i in range(m):
                if i != row and rref[i, col] == self.GF2(1):
                    rref[i] = rref[i] + rref[row]  # Operación XOR

            row += 1

        return rref, pivots

    def resolver(self):
        start_time = time.time()

        b = self.GF2((np.array(self.estado_objetivo) - np.array(self.estado_inicial)) % 2)
        solucion_vector = self._resolver_con_minima_norma(self.A, b)

        if solucion_vector is None:
            return None, 0, time.time() - start_time

        solucion = [i for i in range(self.n) if solucion_vector[i] == self.GF2(1)]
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

    def _resolver_con_minima_norma(self, A, b):
        A_aug = self.GF2(np.hstack([A, b.reshape(-1, 1)]))
        rref, pivots = self._gauss_jordan(A_aug)

        if not self._sistema_consistente(rref, pivots):
            return None

        if len(pivots) == A.shape[1]:
            return self._solucion_unica(rref)

        return self._buscar_solucion_minima(rref, pivots)

    def _sistema_consistente(self, rref, pivots):
        m, n = rref.shape
        for i in range(m):
            if all(rref[i, j] == 0 for j in range(n - 1)) and rref[i, -1] == 1:
                return False
        return True

    def _solucion_unica(self, rref):
        return rref[:, -1]

    def _buscar_solucion_minima(self, rref, pivots):
        n_vars = rref.shape[1] - 1
        libres = [j for j in range(n_vars) if j not in pivots]

        min_sol = None
        min_norma = n_vars + 1

        from itertools import product
        for valores in product([0, 1], repeat=len(libres)):
            x = self.GF2.Zeros(n_vars)
            for var, val in zip(libres, valores):
                x[var] = val

            for i, piv in enumerate(pivots):
                suma = self.GF2(0)
                for j in range(piv + 1, n_vars):
                    suma += rref[i, j] * x[j]
                x[piv] = rref[i, -1] + suma

            norma = int(np.sum(x))
            if norma < min_norma:
                min_norma = norma
                min_sol = x.copy()

        return min_sol

    def _verificar_solucion(self, solucion):
        tablero_simulado = np.array(self.estado_inicial.copy(), dtype=int)
        pulsar = LightsoutDomain(self.filas, self.columnas)
        for celda in solucion:
            tablero_simulado = pulsar.pulsar(celda, tablero_simulado)
        return np.array_equal(tablero_simulado, self.estado_objetivo)


# EJEMPLO DE USO
if __name__ == "__main__":
    filas = 16
    columnas = 16
    estado_inicial = [0] * (filas * columnas)
    estado_objetivo = [1] * (filas * columnas)

    solver = LightsoutLinearAlgebra(filas, columnas, estado_inicial, estado_objetivo)
    solucion, pulsaciones, tiempo = solver.resolver()
