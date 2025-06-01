import re

class LightsoutProblemParser:
    def leer_pddl_problem(filename):
        with open(filename, "r") as file:
            contenido = file.read()

        # Extraer lista de objetos (celdas)
        match = re.search(r'\(:objects\s*(.*?)\s*-\s*celda', contenido, re.DOTALL)
        if not match:
            raise ValueError("No se encontraron objetos de tipo celda en el archivo PDDL.")
        celdas = match.group(1).split()

        # Detectamos el tamaño de la matriz NxM (puede ser no cuadrada)
        filas = max(int(c[1]) for c in celdas)
        columnas = max(int(c[2]) for c in celdas)

        # Se construye la matriz
        matriz = [[(i+1, j+1) for j in range(columnas)] for i in range(filas)]

        # Parseo del estado inicial y objetivo
        estado_inicial = LightsoutProblemParser.extraer_estado(contenido, ":init", celdas, filas, columnas)
        estado_objetivo = LightsoutProblemParser.extraer_estado(contenido, ":goal", celdas, filas, columnas)

        vecinos = LightsoutProblemParser.extraer_vecindad(contenido, celdas)

        return matriz, estado_inicial, estado_objetivo, vecinos
    
    def extraer_estado(contenido, seccion, celdas, filas, columnas):
        estado = [[0] * columnas for _ in range(filas)]  # Inicializa con 0 por defecto
        match = re.search(fr'\({seccion}(.*?)\)(?=\s*\(:|$)', contenido, re.DOTALL)
        
        if match:
            condiciones = match.group(1)

            # Identificar celdas encendidas
            celdas_encendidas = re.findall(r'\(encendida (\w+)\)', condiciones)
            for celda in celdas_encendidas:
                fila, columna = int(celda[1]) - 1, int(celda[2]) - 1
                estado[fila][columna] = 1  # Marcar como encendida

            # Identificar celdas apagadas (not encendida)
            celdas_apagadas = re.findall(r'\(not \(encendida (\w+)\)\)', condiciones)
            for celda in celdas_apagadas:
                fila, columna = int(celda[1]) - 1, int(celda[2]) - 1
                estado[fila][columna] = 0  # Marcar como apagada (opcional, ya es 0 por defecto)

        return estado
    
    def extraer_vecindad(contenido, celdas):
        """Extrae las relaciones de vecindad como una lista indexada."""
        vecinos_lista = re.findall(r'\(vecino (\w+) (\w+)\)', contenido)
        vecinos = [[] for _ in range(len(celdas))]  # Inicializa una lista de listas

        for celda1, celda2 in vecinos_lista:
            i1, i2 = celdas.index(celda1), celdas.index(celda2)
            vecinos[i1].append(i2)

        return vecinos

# Prueba con archivo PDDL
'''
matriz, estado_inicial, estado_objetivo, vecinos = LightsoutProblemParser.leer_pddl_problem("problem_lightsout_5x5.pddl")

print("Matriz de celdas:")
for fila in matriz:
    print(fila)


print("\nEstado inicial:")
print(sum(estado_inicial, []))

print("\nEstado objetivo:")
print(sum(estado_objetivo, []))

print("\nVecindad:")
print(vecinos)
'''
