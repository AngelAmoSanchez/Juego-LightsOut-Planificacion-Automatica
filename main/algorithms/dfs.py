import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from domain.domain_lightsout import LightsoutDomain
import time

class LightsoutDFS:
    def __init__(self, filas, columnas, estado_objetivo):
        self.filas = filas
        self.columnas = columnas
        self.estado_objetivo = estado_objetivo
        self.celdas = filas * columnas

    def objetivo(self, tablero):
        for i in range(len(self.estado_objetivo)):
            if self.estado_objetivo[i] != tablero[i]:
                return False
        return True
    
    def dfs(self):
        pulsar = LightsoutDomain(self.filas, self.columnas)
        acciones = []

        inicio_tiempo = time.time()
        combinaciones = []
        pila = [(0, [0] * self.celdas, False)]
        iteraciones = 0

        while pila:
            print(pila)
            indice, estado_actual, visitado = pila.pop()
            
            if indice == self.celdas:
                print("------------------------------------------------------")
                if visitado:
                    combinaciones.append(estado_actual)
                continue

            pila.append((indice + 1, estado_actual.copy(), visitado))

            nuevo_estado = estado_actual.copy()
            print(f"EA {estado_actual}")
            print(f"Indice: {indice}")
            nuevo_estado[indice] = 1
            print(nuevo_estado)
            pila.append((indice + 1, nuevo_estado, True))

            tablero_desde_cero = ([0] * self.celdas)
            for celda in range(self.celdas):
                if nuevo_estado[celda] == 1:
                    tablero_desde_cero = pulsar.pulsar(celda, tablero_desde_cero.copy())
                    
            if self.objetivo(tablero_desde_cero):
                acciones.append(nuevo_estado)
                break

            iteraciones += 1

        fin_tiempo = time.time()
        tiempo_ejecucion = fin_tiempo - inicio_tiempo
        print(f"Iteraciones de solución (nodos): {iteraciones}")
        print(f"Tiempo de ejecución: {tiempo_ejecucion:.4f} segundos")
        print(f"Solución encontrada: {acciones}")
        # print(f"Pila: {pila}")
        return tiempo_ejecucion, acciones, combinaciones
    
    

    
if __name__ == "__main__":
    filas = 3
    columnas = 3
    estado_objetivo = [1] * (filas * columnas)  # Estado objetivo: todas las celdas encendidas

    dfs_solver = LightsoutDFS(filas, columnas, estado_objetivo)
    dfs_solver.dfs()