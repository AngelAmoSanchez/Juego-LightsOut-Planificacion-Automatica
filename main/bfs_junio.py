import sys
import os
from domain.problem_parser import LightsoutProblemParser
from algorithms.bfs_n_Junio import LightsoutHeuristicSearch

# Obtiene la ruta de la carpeta principal
MAIN_FOLDER = os.path.dirname(os.path.abspath(__file__))

def verificar_carpeta():
    """Verifica que el script se ejecuta desde la carpeta principal."""
    current_folder = os.getcwd()
    if current_folder != MAIN_FOLDER:
        print(f"Error: Este script solo se puede ejecutar desde {MAIN_FOLDER}")
        sys.exit(1)

def ejecutar_bfs_junio(filename, n):
    """Ejecuta BFS junio con el archivo problem en PDDL."""
    try:
        file_path = os.path.abspath(filename)
        matriz, estado_inicial, estado_objetivo, vecinos = LightsoutProblemParser.leer_pddl_problem(file_path)

        filas = len(matriz)
        columnas = len(matriz[0])
        estado_inicial_lista = sum(estado_inicial, [])
        estado_objetivo_lista = sum(estado_objetivo, [])

        bfs_solver = LightsoutHeuristicSearch(filas, columnas, estado_inicial_lista, estado_objetivo_lista, n)
        _, pulsaciones, _ = bfs_solver.heuristic_search()

        pulsar = []
        if pulsaciones is not None:
            for indice, p in enumerate(pulsaciones):  
                if p == 1:
                    pulsar.append(indice + 1)
            print(f"Celdas a pulsar: {pulsar}")

    except Exception as e:
        print(f"Error al ejecutar BFS: {e}")

if __name__ == "__main__":
    verificar_carpeta()

    # Verificar que se proporcionó un archivo como argumento
    if len(sys.argv) != 3:
        print("Uso: python bfs_junio.py <archivo_problem.pddl> <n>")
        sys.exit(1)

    filename = sys.argv[1]  # Obtiene el archivo pasado por comandos
    n = int(sys.argv[2]) # Obtiene el valor de n pasado por comandos
    ejecutar_bfs_junio(filename, n)
