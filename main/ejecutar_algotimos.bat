@echo off
set /p archivo="Ingresa el nombre del archivo PDDL: "
echo Selecciona la variante a ejecutar:
echo 1 - BFS FIFO (bfs_fifo.py)
echo 2 - BFS LIFO (bfs_lifo.py)
echo 3 - DFS (dfs_ej.py)
echo 4 - BFS JUNIO (bfs_junio.py)
set /p opcion="Ingresa el algoritmo a ejecutar: "
if "%opcion%"=="4" (
    set /p n="Ingresa el valor de n (similares) para BFS JUNIO: "
)

if "%opcion%"=="1" (
    python bfs_fifo.py %archivo%
) else if "%opcion%"=="2" (
    python bfs_lifo.py %archivo%
) else if "%opcion%"=="3" (
    python dfs_ej.py %archivo%
) else if "%opcion%"=="4" (
    python bfs_junio.py %archivo% %n%
) else (
    echo Algoritmo incorrecto. Por favor, selecciona 1, 2, 3 o 4.
)

exit