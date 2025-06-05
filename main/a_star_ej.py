import sys
import os
from domain.problem_parser import LightsoutProblemParser
from algorithms.astar import LightsoutAStar

# Obtiene la ruta de la carpeta principal
MAIN_FOLDER = os.path.dirname(os.path.abspath(__file__))

HEURISTICAS_VALIDAS = ["hamming", "hadd", "hmax", "manhattan"]

def verificar_carpeta():
    """Verifica que el script se ejecuta desde la carpeta principal."""
    current_folder = os.getcwd()
    if current_folder != MAIN_FOLDER:
        print(f"Error: Este script solo se puede ejecutar desde {MAIN_FOLDER}")
        sys.exit(1)

def ejecutar_a_star(filename, heuristica):
    """Ejecuta A* con el archivo problem en PDDL."""
    try:
        if heuristica not in HEURISTICAS_VALIDAS:
            print("Opción invalida.")
            return

        file_path = os.path.abspath(filename)
        matriz, estado_inicial, estado_objetivo, vecinos = LightsoutProblemParser.leer_pddl_problem(file_path)

        filas = len(matriz)
        columnas = len(matriz[0])
        estado_inicial_lista = sum(estado_inicial, [])
        estado_objetivo_lista = sum(estado_objetivo, [])

        a_star_solver = LightsoutAStar(filas, columnas, estado_inicial_lista, estado_objetivo_lista, heuristica)
        a_star_solver.resolver()

    except Exception as e:
        print(f"Error al ejecutar A*: {e}")

if __name__ == "__main__":
    verificar_carpeta()

    # Verificar que se proporcionó un archivo como argumento
    if len(sys.argv) != 3:
        print("Uso: python a_star_ej.py <archivo_problem.pddl> <heuristica>")
        sys.exit(1)

    filename = sys.argv[1]  # Obtiene el archivo pasado por comandos
    heuristica = sys.argv[2] # Obtiene la heuristica pasada por comandos
    ejecutar_a_star(filename, heuristica)
