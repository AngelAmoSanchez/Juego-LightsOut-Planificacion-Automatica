@echo off
set /p archivo="Ingresa el nombre del archivo PDDL: "
echo Selecciona la variante a ejecutar:
echo 1 - BFS FIFO (bfs_fifo.py)
echo 2 - BFS LIFO (bfs_lifo.py)
set /p opcion="Ingresa el bfs a ejecutar: "

if "%opcion%"=="1" (
    python bfs_fifo.py %archivo%
) else if "%opcion%"=="2" (
    python bfs_lifo.py %archivo%
) else (
    echo BFS incorrecto. Por favor, selecciona 1 o 2.
)

exit