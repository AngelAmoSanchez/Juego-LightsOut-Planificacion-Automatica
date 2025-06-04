import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from domain.domain_lightsout import LightsoutDomain
import time

class LightsoutDFS:
    def __init__(self, filas, columnas, estado_objetivo, estado_inicial):
        self.filas = filas
        self.columnas = columnas
        self.estado_objetivo = estado_objetivo
        self.celdas = filas * columnas
        self.estado_inicial = estado_inicial

    def objetivo(self, tablero):
        for i in range(len(self.estado_objetivo)):
            if self.estado_objetivo[i] != tablero[i]:
                return False
        return True
    
    def dfs(self):
        pulsar = LightsoutDomain(self.filas, self.columnas)
        acciones = [] # Aquí es donde se va a meter la secuencia de celdas a pulsar

        inicio_tiempo = time.time()
        combinaciones = []
        pila = [(0, [0] * self.celdas, False)] # Inicio de la pila con índice de celdas pulsada a 0, ninguna celda pulsada y no visitado
        iteraciones = 0

        while pila:
            # Cogemos la última celda pulsada, el estado de pulsaciones realizadas y si se ha visitado o no
            indice, estado_actual, visitado = pila.pop() 
            
            # Si ya se han recorrido todas las celdas, saltamos al siguiente ciclo
            if indice == self.celdas:
                if visitado:
                    combinaciones.append(estado_actual)
                continue

            # Añadimos el estado actual pero con un índice de pulsación superior para 
            # después poder seguir el recorrido en profundidad del árbol en el orden 
            # correcto al volver hacia atrás por la rama
            pila.append((indice + 1, estado_actual.copy(), visitado))

            # Se pone a 1 la celda pulsada y se añade a la pila en este nuevo estado 
            # para poder continuar por la rama hacia delante
            nuevo_estado = estado_actual.copy()
            nuevo_estado[indice] = 1
            pila.append((indice + 1, nuevo_estado, True))

            # Se hacen las pulsaciones correspondientes sobre el tablero inicial (de celdas apagadas/encendidas)
            tablero_desde_cero = self.estado_inicial
            for celda in range(self.celdas):
                if nuevo_estado[celda] == 1:
                    tablero_desde_cero = pulsar.pulsar(celda, tablero_desde_cero.copy())
            # Si se consigle el estado objetivo, se sale del ciclo y se devuelve la solución encontrada
            if self.objetivo(tablero_desde_cero):
                acciones.append(nuevo_estado)
                break

            iteraciones += 1

        fin_tiempo = time.time()
        tiempo_ejecucion = fin_tiempo - inicio_tiempo
        print(f"Iteraciones de solución (nodos): {iteraciones}")
        print(f"Tiempo de ejecución: {tiempo_ejecucion:.4f} segundos")
        print(f"Solución encontrada: {acciones}")
        return tiempo_ejecucion, acciones, combinaciones
    
