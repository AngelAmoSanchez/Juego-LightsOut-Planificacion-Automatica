import re

class LightsouProblemParser:
    def leer_pddl_problem(filename):
        with open(filename, "r") as file:
            contenido = file.read()
        # Nos quedamos con la parte de objects
        match = re.search(r'\(:objects\s*(.*?)\s*-\s*celda', contenido, re.DOTALL)
        if not match:
            raise ValueError("No se encontraron objetos de tipo celda en el archivo PDDL.")
        celdas = match.group(1).split()
        
        # Detectamos el tamaño de la matriz NxM (puede ser no cuadrada)
        filas = max(int(c[1]) for c in celdas)
        columnas = max(int(c[2]) for c in celdas)

        # Se construye la matriz
        matriz = [[(i+1, j+1) for j in range(columnas)] for i in range(filas)]

        # Parseo del estado inicial
        estado_inicial = extraer_estado_inicial(contenido, filas, columnas)
        # Parseo del estado objetivo
        estado_objetivo = extraer_estado_objetivo(contenido, filas, columnas)

        return matriz, estado_inicial, estado_objetivo

def extraer_estado_inicial(contenido, tamaño_fila, tamaño_columna):
    estado_inicial = [[0] * tamaño_columna for _ in range(tamaño_fila)]  # Inicializa con 0 por defecto

    # Nos quedamos con la parte de init
    match_init = re.search(r'\(:init(.*?)\)(?=\s*\(:|$)', contenido, re.DOTALL)

    # Nos quedamos con las celdas encendidas
    # Las va a encontrar todas porque aunque lleven el not detecta el patrón
    # Por eso se pone primero la detección de encendidas, si luego las detecta como apagadas, 
    # se cambiarán al estado correcto (apagado)
    # Esto es así porque las celdas las extamos manejando como (X,X) (directamente en la matriz)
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

def extraer_estado_objetivo(contenido, tamaño_fila, tamaño_columna):
    estado_objetivo = [[0] * tamaño_columna for _ in range(tamaño_fila)]  # Inicializa con 0 por defecto

    # Nos quedamos con la parte de goal
    match_goal = re.search(r'\(:goal(.*?)\)(?=\s*\(:|$)', contenido, re.DOTALL)
    
    if match_goal:
        condiciones_objetivo = match_goal.group(1)

        # Nos quedamos con las celdas encendidas
        # Las va a encontrar todas porque aunque lleven el not detecta el patrón
        # Por eso se pone primero la detección de encendidas, si luego las detecta como apagadas, 
        # se cambiarán al estado correcto (apagado)
        # Esto es así porque las celdas las estamos manejando como (X,X) (directamente en la matriz)
        celdas_encendidas = re.findall(r'\(encendida (c\d\d)\)', condiciones_objetivo)
        for celda in celdas_encendidas:
            fila, columna = int(celda[1]) - 1, int(celda[2]) - 1
            estado_objetivo[fila][columna] = 1  # Encendida
        
        # Nos quedamos con las celdas apagadas
        celdas_apagadas = re.findall(r'\(not \(encendida (c\d\d)\)\)', condiciones_objetivo)
        for celda in celdas_apagadas:
            fila, columna = int(celda[1]) - 1, int(celda[2]) - 1
            estado_objetivo[fila][columna] = 0  # Apagada

    return estado_objetivo