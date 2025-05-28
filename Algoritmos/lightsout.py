import re
import copy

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

def pulsar(matriz, celda):
    copia_matriz = matriz.copy()
    fila, columna = celda 
    vecinos = generar_vecinos(len(matriz), len(matriz[0]))
    if(esta_encendida(copia_matriz, fila, columna)):
        copia_matriz[fila-1][columna-1] = 0
    else:
        copia_matriz[fila-1][columna-1] = 1

    for f in range(len(matriz)):
        for c in range(len(matriz[f])):
            if(son_vecinos(vecinos, (fila, columna), (f+1, c+1))):
                if(esta_encendida(copia_matriz, f+1, c+1)):
                    copia_matriz[f][c] = 0
                else:
                    copia_matriz[f][c] = 1
    return copia_matriz



def esta_encendida(matriz_estado, fila, columna):
    """Verifica si una celda en la matriz está encendida (1) o apagada (0)."""
    if 1 <= fila <= len(matriz_estado) and 1 <= columna <= len(matriz_estado[0]):
        return matriz_estado[fila-1][columna-1] == 1  # Devuelve True si está encendida, False si está apagada
    else:
        raise ValueError("La celda especificada está fuera del rango de la matriz.")

# Ejemplo de matriz de estado
matriz_estado = [
    [0, 1, 0, 1, 0],
    [1, 0, 1, 0, 1],
    [0, 0, 1, 0, 0],
    [1, 1, 0, 1, 1],
    [0, 0, 0, 0, 0]
]

# Pruebas
print(esta_encendida(matriz_estado, 1, 2))  # True (Celda encendida)
print(esta_encendida(matriz_estado, 3, 3))  # True
print(esta_encendida(matriz_estado, 5, 5))  # False (Celda apagada)
print(esta_encendida(matriz_estado, 2, 4))  # False


def generar_vecinos(filas, columnas):
    vecinos = {}

    for i in range(1, filas + 1):
        for j in range(1, columnas + 1):
            celda = (i, j)  # Definir celda actual
            vecinos[celda] = []  # Inicializar lista de vecinos

            # Agregar vecinos adyacentes (arriba, abajo, izquierda, derecha)
            if i > 1:  # Arriba
                vecinos[celda].append((i - 1, j))
            if i < filas:  # Abajo
                vecinos[celda].append((i + 1, j))
            if j > 1:  # Izquierda
                vecinos[celda].append((i, j - 1))
            if j < columnas:  # Derecha
                vecinos[celda].append((i, j + 1))

    return vecinos

# Ejemplo para una matriz 5x5
diccionario_vecinos = generar_vecinos(5, 5)

# Imprimir resultado
for celda, lista_vecinos in diccionario_vecinos.items():
    print(f"{celda}: {lista_vecinos}")


def son_vecinos(diccionario_vecinos, celda1, celda2):
    """Verifica si dos celdas son vecinas usando el diccionario."""
    return celda2 in diccionario_vecinos.get(celda1, [])

# Ejemplo de uso con la matriz 5x5
diccionario_vecinos = generar_vecinos(5, 5)

# Pruebas
print(son_vecinos(diccionario_vecinos, (1, 1), (1, 2)))  # True (Vecinos)
print(son_vecinos(diccionario_vecinos, (1, 1), (5, 5)))  # False (No vecinos)
print(son_vecinos(diccionario_vecinos, (3, 3), (3, 4)))  # True
print(son_vecinos(diccionario_vecinos, (2, 2), (4, 4)))  # False


# ------------------- PARSEAR EL PROBLEMA PDDL -------------------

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
    matriz = [[(i+1, j+1) for j in range(tamaño_fila)] for i in range(tamaño_fila)]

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

# ------------------- PARSEAR EL PROBLEMA PDDL -------------------

'''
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
'''

### PROBANDO PULSAR

# Generar matriz inicial
matriz = [
    [0, 1, 0, 1, 0],
    [1, 0, 1, 0, 1],
    [0, 0, 1, 0, 0],
    [1, 1, 0, 1, 1],
    [0, 0, 0, 0, 0]
]


# Generar diccionario de vecinos
diccionario_vecinos = generar_vecinos(len(matriz), len(matriz[0]))

# Imprimir estado inicial
print("Estado inicial:")
for fila in matriz:
    print(fila)

# Simular pulsación
nueva_matriz = pulsar(matriz, (3, 3))

# Imprimir estado después de pulsar (3,3)
print("\nDespués de pulsar (3,3):")
for fila in nueva_matriz:
    print(fila)


'''
Hay algo mal porque la celda (2, 3) debería de ponerse a 0  --> pulsar funciona correctamente
'''