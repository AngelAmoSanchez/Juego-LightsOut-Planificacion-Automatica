import time
from collections import deque
import heapq

import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from domain.problem_parser import LightsoutProblemParser
from domain.domain_lightsout import LightsoutDomain

class LightsoutHeuristicSearch:
    def __init__(self, filas, columnas, estado_inicial, estado_objetivo, n=3):
        self.filas = filas
        self.columnas = columnas
        self.estado_objetivo = estado_objetivo
        self.celdas = filas * columnas
        self.estado_inicial = estado_inicial
        self.n = n  # Número de estados más prometedores a expandir

    def objetivo(self, tablero):
        """Comprueba si el tablero actual coincide con el objetivo"""
        return tablero == self.estado_objetivo

    def heuristica(self, tablero):
        """Calcula la heurística: número de celdas que coinciden con el objetivo"""
        return sum(1 for i in range(self.celdas) if tablero[i] == self.estado_objetivo[i]) 

    def heuristic_search(self):
        pulsar = LightsoutDomain(self.filas, self.columnas)
        
        # Cola de prioridad (heap) ordenada por la heurística
        heap = []
        initial_state = self.estado_inicial
        initial_score = self.heuristica(initial_state)
        heapq.heappush(heap, (-initial_score, initial_state, []))  # Usamos negativo para max-heap
        
        visited = set()
        iteraciones = 0
        start_time = time.time()
        
        while heap:
            _, current_state, path = heapq.heappop(heap)
            current_state_tuple = tuple(current_state)
            
            if current_state_tuple in visited:
                continue
                
            visited.add(current_state_tuple)
            iteraciones += 1
            
            # Verificar si es estado objetivo
            tablero_simulado = [0] * self.celdas
            for celda in range(self.celdas):
                if current_state[celda] == 1:
                    tablero_simulado = pulsar.pulsar(celda, tablero_simulado.copy())
            
            if self.objetivo(tablero_simulado):
                execution_time = time.time() - start_time
                print(f"Solución encontrada en {iteraciones} iteraciones")
                print(f"Tiempo de ejecución: {execution_time:.4f} segundos")
                print(f"Secuencia de pulsaciones: {current_state}")
                return execution_time, current_state, iteraciones
            
            # Generar y evaluar estados vecinos
            neighbors = []
            for celda in range(self.celdas):
                new_state = current_state.copy()
                new_state[celda] = 1 - new_state[celda]  # Toggle la celda
                
                # Calcular heurística para el nuevo estado
                tablero_vecino = [0] * self.celdas
                for c in range(self.celdas):
                    if new_state[c] == 1:
                        tablero_vecino = pulsar.pulsar(c, tablero_vecino.copy())
                
                h = sum(1 for i in range(self.celdas) if tablero_vecino[i] == self.estado_objetivo[i])
                neighbors.append((-h, new_state, path + [celda]))  # Negativo para max-heap
            
            # Ordenar por heurística y tomar los n mejores
            neighbors.sort()
            for i in range(min(self.n, len(neighbors))):
                h, state, p = neighbors[i]
                if tuple(state) not in visited:
                    heapq.heappush(heap, (h, state, p))
        
        # Si no se encontró solución
        execution_time = time.time() - start_time
        print(f"No se encontró solución después de {iteraciones} iteraciones")
        return execution_time, None, iteraciones

domain = LightsoutDomain(5, 5)  # Para tablero 5x5

# Suponiendo que ya tienes cargado el dominio y problema:
# matriz, estado_inicial, estado_objetivo, _ = LightsoutProblemParser.leer_pddl_problem("../domain/problem_lightsout_4x4.pddl")

filas = 5
columnas = 5
estado_objetivo = [1] * (filas * columnas)  # Todas encendidas
estado_inicial = [0] * (filas * columnas)  # Todas encendidas

solver = LightsoutHeuristicSearch(filas, columnas, estado_inicial, estado_objetivo, n=3)
tiempo, solucion, iteraciones = solver.heuristic_search()
