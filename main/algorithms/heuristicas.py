class LightsoutHeuristics:
    def __init__(self, filas, columnas, estado_objetivo):
        self.filas = filas
        self.columnas = columnas
        self.n = filas * columnas
        self.estado_objetivo = estado_objetivo
        self.posiciones_obj = self._posiciones_objetivo()

    def _posiciones_objetivo(self):
        """Posiciones objetivo encendidas"""
        return [i for i, val in enumerate(self.estado_objetivo) if val == 1]

    def hamming(self, estado_actual):
        """
        Heurística de Hamming: Cuenta el número de celdas que no coinciden con el objetivo.

        Returns:
            Número de celdas incorrectas (entero)
        """
        return sum([1 for a, b in zip(estado_actual, self.estado_objetivo) if a != b])

    def manhattan(self, estado_actual):
        """
        Heurística de Manhattan: Suma las distancias mínimas de las celdas estado_actual a las celdas estado_objetivo encendidas

        Returns:
            Suma de distancias Manhattan (entero)
        """

        total = 0
        for idx, val in enumerate(estado_actual):
            # Calculamos solo si las celdas no coinciden con el objetivo
            if val != self.estado_objetivo[idx]:
                # Para poder pasar un índice en una lista a valores de coordenadas (fila, columna)
                i1, j1 = divmod(idx, self.columnas)

                # Calcular distancia Manhattan mínima a cualquier celda de estado_objetivo encendida
                min_dist = min(
                    abs(i1 - i2) + abs(j1 - j2)         # |filas| + |Δcolumnas|
                    for pos in self.posiciones_obj
                    for i2, j2 in [divmod(pos, self.columnas)]
                ) if self.posiciones_obj else 0         # Si no hay objetivos se le asigna el valor 0
                total += min_dist
        return total

    def hadd(self, estado_actual):
        """
        Heurística h_add: Suma de celdas individuales mientras sean diferentes al objetivo.

        Returns:
            Número de celdas diferentes al objetivo (entero)
        """
        return sum(1 for i in range(self.n) if estado_actual[i] != self.estado_objetivo[i])

    def hmax(self, estado_actual):
        """
        Heurística h_max: Indica si existe al menos una diferencia con el objetivo.

        Returns:
            1 si hay al menos una celda incorrecta, 0 si el estado es objetivo (entero)
        """
        return int(any(estado_actual[i] != self.estado_objetivo[i] for i in range(self.n)))
