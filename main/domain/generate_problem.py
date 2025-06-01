def generar_pddl(n, m):
    problem_pddl = f"""(define (problem lightsout-problem)
  (:domain lightsout-domain)
  (:objects
"""

    # Definir las celdas dinámicamente
    celdas = [f"c{i}{j}" for i in range(1, n+1) for j in range(1, m+1)]
    problem_pddl += "    " + " ".join(celdas) + " - celda\n"

    problem_pddl += "  )\n  (:init\n"

    # Definir vecinos automáticamente
    for i in range(1, n+1):
        for j in range(1, m+1):
            actual = f"c{i}{j}"
            vecinos = []
            if i > 1: vecinos.append(f"c{i-1}{j}")  # Arriba
            if i < n: vecinos.append(f"c{i+1}{j}")  # Abajo
            if j > 1: vecinos.append(f"c{i}{j-1}")  # Izquierda
            if j < m: vecinos.append(f"c{i}{j+1}")  # Derecha
            for v in vecinos:
                problem_pddl += f"    (vecino {actual} {v})\n"

    # Definir el estado inicial (todas apagadas)
    for c in celdas:
        problem_pddl += f"    (not (encendida {c}))\n"

    problem_pddl += "  )\n  (:goal\n    (and\n"

    # Estado objetivo: todas encendidas
    for c in celdas:
        problem_pddl += f"      (encendida {c})\n"

    problem_pddl += "    )\n  )\n)"

    # Escribir en archivo
    filename = f"lightsout_problem_{n}x{m}.pddl"
    with open(filename, "w") as f:
        f.write(problem_pddl)

    print(f"Archivo {filename} generado exitosamente.")

# Solicitar datos por consola
if __name__ == "__main__":
    filas = int(input("Introduce el número de filas: "))
    columnas = int(input("Introduce el número de columnas: "))
    generar_pddl(filas, columnas)
