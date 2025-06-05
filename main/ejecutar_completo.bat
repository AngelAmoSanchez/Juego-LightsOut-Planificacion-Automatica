@echo off

:menu_principal
cls
echo ===============================
echo        MENU PRINCIPAL
echo ===============================
echo 1 - Crear nuevo problema PDDL
echo 2 - Ejecutar algoritmos
echo 3 - Salir
echo ===============================
set /p opcion_principal="Selecciona una opcion: "

if "%opcion_principal%"=="1" (
    call :crear_problema
    pause
    goto menu_principal
) else if "%opcion_principal%"=="2" (
    set "archivo="
    call :menu_algoritmos
    goto menu_principal
) else if "%opcion_principal%"=="3" (
    echo Saliendo...
    exit
) else (
    echo Opcion invalida. Intenta de nuevo.
    pause
    goto menu_principal
)

:: ---------------------------
:crear_problema
cls
echo === CREACION DE PROBLEMA PDDL ===
python ./domain/generate_problem.py
goto :eof

echo Nombre de archivo detectado: %archivo%
pause
call :menu_algoritmos
goto :eof

:: ---------------------------
:menu_algoritmos
:algoritmos_loop
cls
echo =====================================
echo    MENU DE EJECUCION DE ALGORITMOS
echo =====================================

if not defined archivo (
    set /p archivo="Ingresa el nombre del archivo PDDL (ej: lightsout_problem_5x5.pddl): "
) else (
    echo Archivo PDDL cargado: %archivo%
)

echo -------------------------------------
echo 1 - BFS FIFO (bfs_fifo.py)
echo 2 - BFS LIFO (bfs_lifo.py)
echo 3 - DFS (dfs_ej.py)
echo 4 - BFS JUNIO (bfs_junio.py)
echo 5 - Algebra Lineal (algebra_lineal.py)
echo 6 - A* (a_star_ej.py)
echo 7 - Volver al menu principal
echo 8 - Salir
echo -------------------------------------
set /p opcion_algo="Selecciona el algoritmo o la accion a ejecutar: "
echo -------------------------------------
if "%opcion_algo%"=="4" (
    set /p n="Ingresa el valor de n (similares) para BFS JUNIO: "
)
if "%opcion_algo%"=="6" (
     set /p heuristica="Ingresa la heuristica para A* (hamming, hadd, hmax, manhattan): "
)

if "%opcion_algo%"=="1" (
    python bfs_fifo.py %archivo%
) else if "%opcion_algo%"=="2" (
    python bfs_lifo.py %archivo%
) else if "%opcion_algo%"=="3" (
    python dfs_ej.py %archivo%
) else if "%opcion_algo%"=="4" (
    python bfs_junio.py %archivo% %n%
) else if "%opcion_algo%"=="5" (
    python algebra_lineal.py %archivo%
) else if "%opcion_algo%"=="6" (
    python a_star_ej.py %archivo% %heuristica%
) else if "%opcion_algo%"=="7" (
    goto menu_principal
) else if "%opcion_algo%"=="8" (
    echo Saliendo...
    exit
) else (
    echo -------------------------------------
    echo Opcion invalida.
)

echo -------------------------------------
pause
goto algoritmos_loop
