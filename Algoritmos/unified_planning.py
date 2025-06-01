'''
from unified_planning.shortcuts import *

# Definir tipos
Celda = UserType("celda")

# Definir predicados
encendida = Fluent("encendida", BoolType(), c=Celda)
vecino = Fluent("vecino", BoolType(), c1=Celda, c2=Celda)

# Definir acción pulsar
pulsar = InstantaneousAction("pulsar", c=Celda)
c = pulsar.parameter("c")

# Alternar el estado de la celda pulsada
pulsar.add_effect(encendida(c), Not(encendida(c)))

# Alternar el estado de los vecinos
n = Variable("n", Celda)
pulsar.add_effect(encendida(n), Not(encendida(n)), vecino(c, n), forall=[n])

# Agregar acción al problema
problem = Problem("lightsout")
problem.add_fluent(encendida)
problem.add_fluent(vecino)
problem.add_action(pulsar)

# Definir objetos (celdas)
celdas = [Object(f"c{i}{j}", Celda) for i in range(1, 6) for j in range(1, 6)]
for celda in celdas:
    problem.add_object(celda)

# Definir relaciones de vecindad
for i in range(5):
    for j in range(5):
        c = celdas[i * 5 + j]
        vecinos = []
        if i > 0: vecinos.append(celdas[(i - 1) * 5 + j])  # Arriba
        if i < 4: vecinos.append(celdas[(i + 1) * 5 + j])  # Abajo
        if j > 0: vecinos.append(celdas[i * 5 + (j - 1)])  # Izquierda
        if j < 4: vecinos.append(celdas[i * 5 + (j + 1)])  # Derecha
        for v in vecinos:
            problem.set_initial_value(vecino(c, v), True)

# Establecer valores iniciales
for celda in celdas:
    problem.set_initial_value(encendida(celda), False)

# Definir el objetivo: encender todas las luces
for celda in celdas:
    problem.add_goal(encendida(celda))


# Resolver el problema con ENHSP
with OneshotPlanner(name="enhsp") as planner:
    result = planner.solve(problem)
    if result.status in unified_planning.engines.results.POSITIVE_OUTCOMES:
        print(f"Plan encontrado: {result.plan}")
    else:
        print("No se encontró un plan.")
'''

from unified_planning.shortcuts import *
from unified_planning.io import PDDLReader

# Crear el planificador ENHSP
planner = OneshotPlanner(name="enhsp")

reader = PDDLReader()
problem = reader.parse_problem("dom_lightsout.pddl", "lightsout-problem-5x5.pddl")

# Resolver el problema
result = planner.solve(problem)

# Mostrar el plan encontrado
if result.status in unified_planning.engines.results.POSITIVE_OUTCOMES:
    print(f"Plan encontrado:\n{result.plan}")
else:
    print("No se encontró un plan.")


