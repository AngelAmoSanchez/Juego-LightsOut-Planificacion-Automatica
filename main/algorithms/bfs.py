import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from collections import deque 
import copy
import time
from domain.domain_lightsout import LightsoutDomain

class LightsoutBFS:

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
    
    def bfs_fifo(self):
        pulsar = LightsoutDomain(self.filas, self.columnas)

        # Se utiliza una cola FIFO (First In, First Out) para almacenar los estados
        # 'tablero' es una lista de 0 y 1 que representa las celdas que hay que pulsar (independientemente del orden)
        cola = deque([({'tablero': [0] * self.celdas, 'iteracion': 0}, set())])
        combinaciones, acciones, objetivo_alcanzado = [], [], False
        start_time = time.time()
        iteraciones = 0

        while cola:
            # Obtenemos el primer esytado de la cola (siguiendo su orden natural) y 
            # el conjunto de estados visitados del último elemento (tupla) de la pila
            estado, visitados = cola.popleft()
            estado_actual, ultima_pulsacion = estado['tablero'], estado['iteracion'] # Lista de pulsaciones y última celda pulsada

            # Si ya se ha visitado el estado, saltamos a la siguiente iteración
            if tuple(estado_actual) in visitados:
                continue
            
            visitados.add(tuple(estado_actual)) # Se añade el estado a los visitados
            combinaciones.append(estado_actual.copy())

            # Si ya hemos pulsado en todas las celdas (es decir, nos salimos del 0 al self.celdas - 1)
            if ultima_pulsacion >= self.celdas:
                tablero_desde_cero = self.estado_inicial
                # Aplicamos las pulsaciones realizadas al estado inicial del tablero
                for celda in range(self.celdas):
                    if estado_actual[celda] == 1:
                        tablero_desde_cero = pulsar.pulsar(celda, tablero_desde_cero.copy())
                # Si es el estado objetivo, salimos del bucle para devolver la solución
                if self.objetivo(tablero_desde_cero):
                    acciones.append(estado_actual)
                    objetivo_alcanzado = True
                    break
                # Si no es el estado objetivo, seguimos explorando por la siguiente iteración
                continue

            # En caso de que la pulsación se encuentre dentro del rango (0, self.celdas - 1)
            # Se generan nuevos estados pulsando cada celda desde la última pulsación
            for i in range(ultima_pulsacion, self.celdas):
                nuevo_tablero = estado_actual.copy()  # Copiamos el estado actual para no modificar el original
                nuevo_tablero[i] = 1 # Se pulsa la celda i

                # Se añade el nuvo estado generado con la pulsación realizada y la iteracion realizada
                cola.append(({'tablero': nuevo_tablero, 'iteracion': i + 1}, visitados.copy()))

                tablero_desde_cero = self.estado_inicial
                # Recorremos las celdas
                for celda in range(self.celdas):
                    # Si se ha pulsado la celda por la que vamos iterando
                    if nuevo_tablero[celda] == 1:
                        # Se hacen las pulsaciones correspondientes sobre el tablero (desde el estado inicial que nos hayan pasado)
                        tablero_desde_cero = pulsar.pulsar(celda, tablero_desde_cero.copy())
                # Una vez pulsadas las celdas correspondientes
                # Si el tablero (encendido/apagado) coincide con el objetivo
                if self.objetivo(tablero_desde_cero):
                    acciones.append(nuevo_tablero)
                    objetivo_alcanzado = True
                    break

            iteraciones += 1
            if objetivo_alcanzado:
                break

        execution_time = time.time() - start_time
        print(f"Iteraciones de solución (nodos): {iteraciones}")
        print(f"Tiempo de ejecución: {execution_time:.4f} segundos")
        print(f"Solución encontrada: {acciones}")
        
        return execution_time, acciones, combinaciones

    
    def bfs_lifo(self):
        pulsar = LightsoutDomain(self.filas, self.columnas)

        # Se utiliza una pila, que se manejará como una cola por la forma en la que se añaden y extraen los estados
        # 'tablero' es una lista de 0 y 1 que representa las celdas que hay que pulsar (independientemente del orden)
        pila, combinaciones, acciones = [({'tablero': [0] * self.celdas, 'iteracion': 0}, set())], [], []
        objetivo_alcanzado = False
        start_time = time.time()
        iteraciones = 0

        while pila:
            # Obtenemos el últmio estado de la pila y el conjunto de estados visitados del último elemento (tupla) de la pila
            estado, visitados = pila.pop() 
            estado_actual, ultima_pulsacion = estado['tablero'], estado['iteracion'] # Lista de pulsaciones y última celda pulsada

            # Si ya se ha visitado el estado, saltamos a la siguiente iteración
            if tuple(estado_actual) in visitados:
                continue
            
            visitados.add(tuple(estado_actual)) # Se añade el estado a los visitados
            combinaciones.append(estado_actual.copy())

            # Si ya hemos pulsado en todas las celdas (es decir, nos salimos del 0 al self.celdas - 1)
            if ultima_pulsacion >= self.celdas:
                tablero_desde_cero = self.estado_inicial
                # Aplicamos las pulsaciones realizadas al estado inicial del tablero
                for celda in range(self.celdas):
                    if estado_actual[celda] == 1:
                        tablero_desde_cero = pulsar.pulsar(celda, tablero_desde_cero.copy())
                # Si es el estado objetivo, salimos del bucle para devolver la solución
                if self.objetivo(tablero_desde_cero):
                    acciones.append(estado_actual)
                    break
                # Si no es el estado objetivo, seguimos explorando por la siguiente iteración
                continue

            # En caso de que la pulsación se encuentre dentro del rango (0, self.celdas - 1)
            # Se generan nuevos estados pulsando cada celda desde la última pulsación
            for i in range(self.celdas - 1, ultima_pulsacion - 1, -1):
                nuevo_tablero = estado_actual.copy() # Copiamos el estado actual para no modificar el original
                nuevo_tablero[i] = 1 # Se pulsa la celda i

                # Se añade el nuvo estado generado con la pulsación realizada y la iteracion realizada
                pila.append(({'tablero': nuevo_tablero, 'iteracion': i + 1}, visitados.copy()))

                tablero_desde_cero = self.estado_inicial
                # Recorremos las celdas
                for celda in range(self.celdas):
                    # Si se ha pulsado la celda por la que vamos iterando
                    if nuevo_tablero[celda] == 1:
                        # Se hacen las pulsaciones correspondientes sobre el tablero (desde el estado inicial que nos hayan pasado)
                        tablero_desde_cero = pulsar.pulsar(celda, tablero_desde_cero.copy())
                # Una vez pulsadas las celdas correspondientes
                # Si el tablero (encendido/apagado) coincide con el objetivo
                if self.objetivo(tablero_desde_cero):
                    acciones.append(nuevo_tablero)
                    objetivo_alcanzado = True
                    break

            iteraciones += 1
            if objetivo_alcanzado:
                break

        execution_time = time.time() - start_time
        print(f"Iteraciones de solución (nodos): {iteraciones}")
        print(f"Tiempo de ejecución: {execution_time:.4f} segundos")
        print(f"Solución encontrada: {acciones}")
        
        return execution_time, acciones, combinaciones
