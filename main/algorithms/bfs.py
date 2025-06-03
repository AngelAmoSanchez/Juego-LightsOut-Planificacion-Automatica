from collections import deque 
import copy
import time
from domain.domain_lightsout import LightsoutDomain

class LightsoutBFS:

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
    
    def bfs_fifo(self):
        pulsar = LightsoutDomain(self.filas, self.columnas)

        # Se utiliza una cola FIFO (First In, First Out) para almacenar los estados
        # 'tablero' es una lista de 0 y 1 que representa las celdas que hay que pulsar (independientemente del orden)
        cola = {
                'cola': deque([({'tablero': [0] * self.celdas, 'iteracion': 0}, set())]),
                'combinaciones': []
                }

        objetivo_alcanzado = False
        acciones = []

        # Medir tiempo de ejecución
        start_time = time.time()
        iteraciones = 0

        while cola['cola']:
            visitados = cola['cola'][0][1]  # Conjunto de estados visitados del primer elemento (tupla) de la cola
            ultimo_estado = cola['cola'].popleft()[0] # Primer diccionario (tablero - iteracion) insertado en la cola (el siguiente en la cola)
            estado_actual = ultimo_estado['tablero'] # Primer diccionario insertado en la cola
            ultima_pulsacion = ultimo_estado['iteracion'] # Última celda pulsada

            # Mientras queden celdas por pulsar (es decir, la útltima pulsada sea menor que el número de celdas)
            if ultima_pulsacion < self.celdas:
                # Si aún no se ha visitado el estado (es decir, aún no se ha probado a pulsar esas celdas que indican el estado)
                if tuple(estado_actual) not in visitados:
                    visitados.add(tuple(estado_actual)) # La añadimos a visitados (para no volver a repetir)
                    cola['combinaciones'].append(estado_actual.copy()) # La añadimos a las combinaciones de pulsaciones ya probadas

                    # Se generan nuevos estados pulsando cada celda desde la última pulsación (en adelante)
                    for i in range(ultima_pulsacion, self.celdas, 1):
                        nuevo_tablero = estado_actual.copy() # Copiamos el estado actual para no modificar el original
                        nuevo_tablero[i] = 1 # Se pulsa la celda i
                        print(nuevo_tablero)

                        # Se añade el nuvo estado generado con la pulsación realizada y la iteracion realizada
                        cola['cola'].append(
                            ({'tablero': nuevo_tablero, 'iteracion': i + 1}, visitados.copy())
                        )

                        tablero_desde_cero = [0] * self.celdas #Tablero con todo a 0
                        # Recorremos las celdas (del 0 al 24)
                        for celda in range(self.celdas):
                            # Si se ha pulsado la celda por la que vamos iterando
                            if nuevo_tablero[celda] == 1:
                                # Se hacen las pulsaciones correspondientes sobre un tablero limpio
                                # este tablero si correspondería a encendido/apagado
                                tablero_desde_cero = pulsar.pulsar(celda, tablero_desde_cero.copy())
                        # Una vez pulsadas las celdas correspondientes
                        # Si el tablero (encendido/apagado) coincide con el objetivo
                        if self.objetivo(tablero_desde_cero):
                            acciones.append(nuevo_tablero) # Se añaden las pulsaciones que hay que realizar sobre el tablero
                            objetivo_alcanzado = True # Se marca que se ha alcanzado el objetivo
                            break # Salimos del bucle

                    iteraciones += 1 
            
            # En el caso de que ya no queden celdas por pulsar en la rama (es decir, la última pulsación sea igual al número de celdas)
            # esto no quiere decir que se hayan pulsado todas las celdas, sino que la última que se ha pulsado es la última del tablero
            # Si aún no se ha visitado el estado (es decir, aún no se ha probado a pulsar esas celdas, aunque si se haya pulsado la última)
            elif tuple(estado_actual) not in visitados:
                cola['combinaciones'].append(estado_actual) # La añadimos a las combinaciones de pulsaciones ya probadas

                tablero_desde_cero = [0] * self.celdas # Tablero con todo a 0 (para comprobar el encendido/apagado)
                # Recorremos las celdas (del 0 al 24)
                for celda in range(self.celdas):
                    if estado_actual[celda] == 1: # Si se ha pulsado la celda por la que vamos iterando
                        tablero_desde_cero = pulsar.pulsar(celda, tablero_desde_cero.copy()) # Se hacen las pulsaciones correspondientes sobre un tablero limpio (todo apagado)

                # Una vez pulsadas las celdas correspondientes
                # Si el tablero (encendido/apagado) coincide con el objetivo
                if self.objetivo(tablero_desde_cero):
                    acciones.append(estado_actual) # Se añaden las pulsaciones que hay que realizar sobre el tablero
                    objetivo_alcanzado = True # Se marca que se ha alcanzado el objetivo
                    break # Salimos del bucle
            
            if objetivo_alcanzado: # Si se ha alcanzado el objetivo, salimos del bucle
                break

        # Medir tiempo de ejecución
        end_time = time.time()
        execution_time = end_time - start_time

        print(f"Iteraciones de solución (nodos): {iteraciones}")
        print(f"Tiempo de ejecución: {execution_time:.4f} segundos")
        print(f"Solución encontrada: {acciones}")
        
        return execution_time, acciones, cola['combinaciones']
    
    def bfs_lifo(self):
        pulsar = LightsoutDomain(self.filas, self.columnas)

        # Se utiliza una pila, que se manejará como una cola por la forma en la que se añaden y extrane los estados
        # 'tablero' es una lista de 0 y 1 que representa las celdas que hay que pulsar (independientemente del orden)
        pila = {
            'pila': [({'tablero': [0] * self.celdas, 'iteracion': 0}, set())],
            'combinaciones': []
        }

        objetivo_alcanzado = False
        acciones = []

        # Medir tiempo de ejecución
        start_time = time.time()
        iteraciones = 0

        while pila['pila']:
            visitados = pila['pila'][-1][1]  # Conjunto de estados visitados del último elemento (tupla) de la pila
            ultimo_estado = pila['pila'].pop()[0] # Último diccionario (tablero - iteracion) insertado en la pila
            estado_actual = ultimo_estado['tablero'] # Último tablero insertado en la pila
            ultima_pulsacion = ultimo_estado['iteracion'] # Última celda pulsada (para 5x5 sería hasta la 24?)

            # Mientras queden celdas por pulsar (es decir, la útltima pulsada sea menor que el número de celdas)
            if ultima_pulsacion < self.celdas:
                # Si aún no se ha visitado el estado (es decir, aún no se ha probado a pulsar esas celdas que indican el estado)
                if tuple(estado_actual) not in visitados:
                    visitados.add(tuple(estado_actual)) # La añadimos a visitados (para no volver a repetir)
                    pila['combinaciones'].append(estado_actual.copy()) # La añadimos a las combinaciones de pulsaciones ya probadas

                    # Se generan nuevos estados pulsando cada celda desde la última pulsación
                    # for i in range(24, 0 - 1, -1)  --> Tendrías todas por pulsar en la 1ª iteración (del 24 al 0)
                    for i in range(self.celdas - 1, ultima_pulsacion - 1, -1):
                        nuevo_tablero = estado_actual.copy() # Copiamos el estado actual para no modificar el original
                        nuevo_tablero[i] = 1 # Se pulsa la celda i
                        print(nuevo_tablero)

                        # Se añade el nuvo estado generado con la pulsación realizada y la iteracion realizada
                        pila['pila'].append(
                            ({'tablero': nuevo_tablero, 'iteracion': i + 1}, visitados.copy())
                        )

                        tablero_desde_cero = [0] * self.celdas #Tablero con todo a 0
                        # Recorremos las celdas (del 0 al 24)
                        for celda in range(self.celdas):
                            # Si se ha pulsado la celda por la que vamos iterando
                            if nuevo_tablero[celda] == 1:
                                # Se hacen las pulsaciones correspondientes sobre un tablero limpio
                                # este tablero si correspondería a encendido/apagado
                                tablero_desde_cero = pulsar.pulsar(celda, tablero_desde_cero.copy())
                        # Una vez pulsadas las celdas correspondientes
                        # Si el tablero (encendido/apagado) coincide con el objetivo
                        if self.objetivo(tablero_desde_cero):
                            acciones.append(nuevo_tablero) # Se añaden las pulsaciones que hay que realizar sobre el tablero
                            objetivo_alcanzado = True # Se marca que se ha alcanzado el objetivo
                            break # Salimos del bucle

                    iteraciones += 1 
            
            # En el caso de que ya no queden celdas por pulsar en la rama (es decir, la última pulsación sea igual al número de celdas)
            # esto no quiere decir que se hayan pulsado todas las celdas, sino que la última que se ha pulsado es la última del tablero
            # Si aún no se ha visitado el estado (es decir, aún no se ha probado a pulsar esas celdas, aunque si se haya pulsado la última)
            elif tuple(estado_actual) not in visitados:
                pila['combinaciones'].append(estado_actual) # La añadimos a las combinaciones de pulsaciones ya probadas

                tablero_desde_cero = [0] * self.celdas # Tablero con todo a 0 (para comprobar el encendido/apagado)
                # Recorremos las celdas (del 0 al 24)
                for celda in range(self.celdas):
                    if estado_actual[celda] == 1: # Si se ha pulsado la celda por la que vamos iterando
                        tablero_desde_cero = pulsar.pulsar(celda, tablero_desde_cero.copy()) # Se hacen las pulsaciones correspondientes sobre un tablero limpio (todo apagado)

                # Una vez pulsadas las celdas correspondientes
                # Si el tablero (encendido/apagado) coincide con el objetivo
                if self.objetivo(tablero_desde_cero):
                    acciones.append(estado_actual) # Se añaden las pulsaciones que hay que realizar sobre el tablero
                    objetivo_alcanzado = True # Se marca que se ha alcanzado el objetivo
                    break # Salimos del bucle
            
            if objetivo_alcanzado: # Si se ha alcanzado el objetivo, salimos del bucle
                break

        # Medir tiempo de ejecución
        end_time = time.time()
        execution_time = end_time - start_time

        print(f"Iteraciones de solución (nodos): {iteraciones}")
        print(f"Tiempo de ejecución: {execution_time:.4f} segundos")
        print(f"Solución encontrada: {acciones}")
        
        return execution_time, acciones, pila['combinaciones']