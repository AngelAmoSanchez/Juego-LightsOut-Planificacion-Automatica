@echo off
set /p archivo="Ingresa el nombre del archivo PDDL: "
echo Selecciona la variante a ejecutar:
echo 1 - BFS FIFO (bfs_fifo.py)
echo 2 - BFS LIFO (bfs_lifo.py)
echo 3 - DFS (dfs_ej.py)
echo 4 - BFS JUNIO (bfs_junio.py)
echo 5 - Algebra Lineal (algebra_lineal.py)
echo 6 - A* - A star (a_star_ej.py)
set /p opcion="Ingresa el algoritmo a ejecutar: "
if "%opcion%"=="4" (
    set /p n="Ingresa el valor de n (similares) para BFS JUNIO: "
)
if "%opcion%"=="6" (
    set /p heuristica="Ingresa la heuristica que se desea utilizar para A* entre 'hadd', 'hmax', 'hamming' o 'manhattan': "
)

if "%opcion%"=="1" (
    python bfs_fifo.py %archivo%
) else if "%opcion%"=="2" (
    python bfs_lifo.py %archivo%
) else if "%opcion%"=="3" (
    python dfs_ej.py %archivo%
) else if "%opcion%"=="4" (
    python bfs_junio.py %archivo% %n%
) else if "%opcion%"=="5" (
    python algebra_lineal.py %archivo%
) else if "%opcion%"=="6" (
    python a_star_ej.py %archivo% %heuristica%
) else (
    echo Algoritmo incorrecto. Por favor, selecciona 1, 2, 3, 4, 5 o 6.
)

exit