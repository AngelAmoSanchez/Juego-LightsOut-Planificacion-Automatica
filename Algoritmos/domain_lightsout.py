class LightsoutDomain:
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
    

def son_vecinos(diccionario_vecinos, celda1, celda2):
    """Verifica si dos celdas son vecinas usando el diccionario."""
    return celda2 in diccionario_vecinos.get(celda1, [])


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

