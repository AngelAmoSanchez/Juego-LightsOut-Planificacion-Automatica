# Planificación automática aplicada a Lightsout

## Introducción

EL objetivo principal de este trabajo es la realización de un sistema capaz de resolver el juego Lightsout, utilizando algoritmos de planificación automática. El sistema se representa mediante ficheros PDDL, por un lado el dominio, y por otro archivos de problema que se generará automáticamente en función del tamaño del tablero que se quiera resolver. Estos ficheros se traducen a Python para la resolución del tablero mediante el algoritmo de planificación deseado.

## Cómo usar el sistema

En primer lugar, se debe entrar en la carpeta principal del proyecto `main`.
```
cd main
```

Antes de continuar se tienen que instalar algunas dependencias necesarias para la ejecución de algunos algoritmos.

Instalamos la bibliotecca `galois` para el algoritmo de Álgebra Lineal. Para ello, ejecutamos el siguiente comando en la consola:
```
pip install galois
```
También instalamos numpy:
```
pip install numpy
```

Ahora cotinuamos con el proceso de ejecución de los algoritmos. Para ello, se ha creado un archivo `.bat` desde el que se pueden ejecutar todos los algritmos, además de crear archivos de problema para tableros de distintos tamaños. Para ejecutar este archivo (desde la carpeta `main` a la que hemos debido entrar anteirormente), ejecutamos el siguiente comando en la consola:
```
./ejecutar_completo.bat
```

Una vez introducido este comando, aparecerá un menú con distintas opciones, tendrá la siguiente apariencia:
```
===============================
       MENU PRINCIPAL
===============================
1 - Crear nuevo problema PDDL
2 - Ejecutar algoritmos
3 - Salir
===============================
Selecciona una opcion: 
```

Donde vemos "selecciona una opción", debemos introducir un número en función de lo que deseemos hacer:

#### **1: Crear un nuevo archivo de problema en PDDL**. 
Aquí debemos introducir el número de filas y de columnas que tendrá el tablero a resolver.Tendrá la siguiente apariencia:
``` 
=== CREACION DE PROBLEMA PDDL ===
Introduce el número de filas: 3
Introduce el número de columnas: 3
Archivo lightsout_problem_3x3.pddl generado exitosamente.
Presione una tecla para continuar . . . 
```

#### **2: Ejecución de algoritmos**

Si elegimo esta opción, en primer lugar, nos pregunatará el archivo de problema PDDL que queremos resolver.

```
=====================================
   MENU DE EJECUCION DE ALGORITMOS
=====================================
Ingresa el nombre del archivo PDDL (ej: lightsout_problem_5x5.pddl): 
```	

Al introducir el nombre del archivo, nos aparecerá el siguiente menú de opciones:

```
-------------------------------------
1 - BFS FIFO (bfs_fifo.py)
2 - BFS LIFO (bfs_lifo.py)
3 - DFS (dfs_ej.py)
4 - BFS JUNIO (bfs_junio.py)
5 - Algebra Lineal (algebra_lineal.py)
6 - A* (a_star_ej.py)
7 - Volver al menu principal
8 - Salir
-------------------------------------
Selecciona el algoritmo o la accion a ejecutar:
```

Aquí debemos seleccionar el algoritmo que deseamos ejecutar. En caso de seleccionar la opción 4, nos preguntará el valor de `n` de la siguiente forma:
```
-------------------------------------
Selecciona el algoritmo o la accion a ejecutar: 4 
-------------------------------------
Ingresa el valor de n (similares) para BFS JUNIO:
```
Tras ingresar el valor, se ejecutará el algoritmo. Por defecto tiene un valor de `n=3`.

En caso de seleccionar la opción 6, nos preguntará la heurística que deseamos utilizr con el algoritmo A*. Esto será de la siguiente forma:
```
-------------------------------------
Selecciona el algoritmo o la accion a ejecutar: 6
-------------------------------------
Ingresa la heuristica para A* (hamming, hadd, hmax, manhattan):
```
Se debe escribir la heurística que se desea utilizar con la escritura que aparece en los parétesis.

### Para Unified Planning

Si se quiere ejecutar la comprobación de resolución del problema con el planificador Unified Planing y ENHSP, utilizando el dominio y problema correspondientes, se debe ejecutar el archivo `unified_planning.py` con el clásico comando de Python.
```
python unified_planning.py
```

Se deberán instalar las siguienes bibliotecas si no se tienen instaladas previamente para poder hacer uso de las mismas:
```
pip install unified-planning

pip install --pre unified-planning[enhsp]
```

## Integrantes

Este trabajo académico ha sido realizado por Ángel Amo Sánchez y Cristina Fernández Chica.
