import re

def lightsout_domain(problem):

    #  leer_problema(problem)  -->  Tiene que devolver, la matriz, una matriz que indique las celdas encendidas o apagadas 
    # con 0 y 1 (estado inicial), y una matriza con las celdas apagadas o encendidas a las que queremos llegar (estado final)
    matriz, matriz_inicial, matriz_objetivo = leer_pddl_problem(problem)

    """
    # problem será el problema parseado, de manera que obtengamos los objetos
    # el estado inicial, con las celdas encendidas y apagadas presentes
    # y los vecinos definidos (estos en realidad se pueden autodefinir al saber el tabmaño de la matriz)
    # # habria que hacer una función vecinos que dependiese de la cantidad de filas y columnas (vamos a suponer matriz cuadrada por el momento)

    """
    
# def leer_problema(problem):

def leer_pddl_problem(filename):
    with open(filename, "r") as file:
        contenido = file.read()
    # Extraer objetos (celdas)
    match = re.search(r'\(:objects\s*(.*?)\s*-\s*celda', contenido, re.DOTALL)
    if not match:
        raise ValueError("No se encontraron objetos de tipo celda en el archivo PDDL.")
    celdas = match.group(1).split()
    # Determinar estructura matricial (tamaño basado en cantidad de celdas)
    tamaño_fila = int(len(celdas) ** 0.5)  # Suponiendo matriz cuadrada
    matriz = [celdas[i:i + tamaño_fila] for i in range(0, len(celdas), tamaño_fila)]
    
    estado_inicial = extraer_estado_inicial(contenido, tamaño_fila, tamaño_fila)

    estado_objetivo = extraer_estado_objetivo(contenido, tamaño_fila, tamaño_fila)

    return matriz, estado_inicial, estado_objetivo

def extraer_estado_inicial(contenido, tamaño_fila, tamaño_columna):
    estado_inicial = [[0] * tamaño_columna for _ in range(tamaño_fila)]  # Inicializa con 0 por defecto

    match_init = re.search(r'\(:init(.*?)\)(?=\s*\(:|$)', contenido, re.DOTALL)

    # Extraer todas las celdas encendidas
    celdas_encendidas = re.findall(r'\(encendida (c\d\d)\)', match_init.group(1))
    for celda in celdas_encendidas:
        fila, columna = int(celda[1]) - 1, int(celda[2]) - 1
        estado_inicial[fila][columna] = 1  # Marcar como encendida

    # Extraer todas las celdas apagadas (not encendida)
    celdas_apagadas = re.findall(r'\(not \(encendida (c\d\d)\)\)', match_init.group(1))
    for celda in celdas_apagadas:
        fila, columna = int(celda[1]) - 1, int(celda[2]) - 1
        estado_inicial[fila][columna] = 0  # Marcar como apagada (opcional, ya es 0 por defecto)

    return estado_inicial

import re

def extraer_estado_objetivo(contenido, tamaño_fila, tamaño_columna):
    estado_objetivo = [[0] * tamaño_columna for _ in range(tamaño_fila)]  # Inicializa con 0 por defecto

    # Extraer todas las celdas encendidas y apagadas en el estado objetivo
    match_goal = re.search(r'\(:goal(.*?)\)(?=\s*\(:|$)', contenido, re.DOTALL)
    
    if match_goal:
        condiciones_objetivo = match_goal.group(1)

        # Capturar todas las celdas encendidas
        celdas_encendidas = re.findall(r'\(encendida (c\d\d)\)', condiciones_objetivo)
        for celda in celdas_encendidas:
            fila, columna = int(celda[1]) - 1, int(celda[2]) - 1
            estado_objetivo[fila][columna] = 1  # Marcar como encendida
        
        # Capturar todas las celdas apagadas (not encendida)
        celdas_apagadas = re.findall(r'\(not \(encendida (c\d\d)\)\)', condiciones_objetivo)
        for celda in celdas_apagadas:
            fila, columna = int(celda[1]) - 1, int(celda[2]) - 1
            estado_objetivo[fila][columna] = 0  # Marcar como apagada

    return estado_objetivo



# Ejemplo de uso con archivo "problem.pddl"
matriz, estado_inicial, estado_objetivo = leer_pddl_problem("problem_lightsout.pddl")

print("Matriz de celdas:")
for fila in matriz:
    print(fila)

print("\nEstado inicial:")
for fila in estado_inicial:
    print(fila)

print("\nEstado objetivo:")
for fila in estado_objetivo:
    print(fila)



def calcular_adyacencias(matriz):
    filas = len(matriz)
    columnas = len(matriz[0])
    adyacencias = {}

    for i in range(filas):
        for j in range(columnas):
            celda = (i, j)  # Representamos la celda como (fila, columna)
            adyacencias[celda] = []  # Inicializamos su lista de vecinos

            # Adyacencia hacia arriba
            if i > 0:
                adyacencias[celda].append((i-1, j))
            # Adyacencia hacia abajo
            if i < filas - 1:
                adyacencias[celda].append((i+1, j))
            # Adyacencia hacia la izquierda
            if j > 0:
                adyacencias[celda].append((i, j-1))
            # Adyacencia hacia la derecha
            if j < columnas - 1:
                adyacencias[celda].append((i, j+1))

    return adyacencias