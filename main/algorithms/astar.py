import heapq
import time
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from domain.problem_parser import LightsoutProblemParser
from domain.domain_lightsout import LightsoutDomain
from algorithms.heuristicas import LightsoutHeuristics

class LightsoutAStar:
    def __init__(self, filas, columnas, estado_inicial, estado_objetivo, heuristica='hamming'):
        self.filas = filas
        self.columnas = columnas
        self.n = filas * columnas
        self.estado_inicial = estado_inicial
        self.estado_objetivo = estado_objetivo
        self.domain = LightsoutDomain(filas, columnas)
        self.heuristica_nombre = heuristica
        self.heuristics = LightsoutHeuristics(filas, columnas, estado_objetivo)

    # Definimos la heurística en función a lo elegido por consola
    def heuristica(self, estado):
        h = self.heuristics
        if self.heuristica_nombre == 'hamming':
            return h.hamming(estado)
        elif self.heuristica_nombre == 'manhattan':
            return h.manhattan(estado)
        elif self.heuristica_nombre == 'hadd':
            return h.hadd(estado)
        elif self.heuristica_nombre == 'hmax':
            return h.hmax(estado)
        else:
            raise ValueError(f"Heurística '{self.heuristica_nombre}' no reconocida")

    def resolver(self):
        start_time = time.time()

        inicio = tuple(self.estado_inicial)
        objetivo = tuple(self.estado_objetivo)

        cola = []   # Inicialización de la cola de prioridad (en función de la heuristica)
        heapq.heappush(cola, (self.heuristica(inicio), 0, inicio, []))  # (f, g, estado, camino)
        g_cost = {inicio: 0}    # Inicialización de los costes conocidos
        cerrados = set()    # Inicialización del conjunto de estados ya pasados anteriormente

        while cola:
            f, g, actual, camino = heapq.heappop(cola)  # Cogemos el menor valor de la cola

            if actual == objetivo:      #Si es el objetivo lo devolvemos e imprimimos la solución
                tiempo_ejecución = time.time() - start_time
                if camino:
                    # Cambiamos el nombre de la heurística de "heuristicas.py" en función a lo escrito por consola
                    print(f"Tiempo de ejecución: {tiempo_ejecución:.4f} segundos usando '{self.heuristica_nombre}'")
                    # Hemos optado por mostrar las celdas concretas a pulsar
                    print(f"Celdas a pulsar: {camino}")
                    # Cantidad de celdas que se han pulsado
                    print(f"Número de pulsaciones: {len(camino)}")
                else:
                    print(f"No se encontró solución después de {len(camino)} pulsaciones")
                return camino, len(camino), tiempo_ejecución

            # Para evitar reexpansiones, bucles o ser más lento registramos los estados ya pasados
            if actual in cerrados:
                continue
            cerrados.add(actual)

            # Por cada celda en el tablero
            for i in range(self.n):
                siguiente = tuple(self.domain.pulsar(i, list(actual)))      # Tomamos el siguiente estado de la celda "i"
                nuevo_g = g + 1     # Incrementamos el coste del estado actual

                # Se busca en el diccionario de costes conocidos y comprobamos que el siguiente estado no tenga ninguna entrada
                # y además, que el coste del siguiente estado sea igual o mayor que el estado actual (comparándolo con él más uno)
                if siguiente not in g_cost or nuevo_g < g_cost[siguiente]:
                    # Se actualizan los datos de los costes, camino y prioridad (heuristica) en función del nuevo estado
                    g_cost[siguiente] = nuevo_g
                    nuevo_camino = camino + [i]
                    h = self.heuristica(list(siguiente))
                    heapq.heappush(cola, (nuevo_g + h, nuevo_g, siguiente, nuevo_camino)) # Se añade a la cola

        return None, 0, time.time() - start_time
