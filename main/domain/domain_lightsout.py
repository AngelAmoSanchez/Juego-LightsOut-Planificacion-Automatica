class LightsoutDomain:

    # Inicialización de dimensiones del tablero (pendiente de modificación en 
    # función de lo que se obtiene del parseador del problema, ver a la hora de ejecutar)
    def __init__(self, filas, columnas):
        self.filas = filas
        self.columnas = columnas

    # Cambiar de encndido a apagado y viceversa 
    # (realmente si el tablero empieza como todo apagado o todo encendido es indiferente, 
    # nosotros lo que tenemos que hacer es cambiar de 0 a 1 y viceversa)
    def xor(self, celda):
        return celda ^ 1
    
    # Cálculo de los vecinos de una celda, de momento se deja así, en función 
    # de la facilidad para manejar los datos obbtenidos de la lectura del archivo 
    # problem, lo dejamos o lo quitamos
    def vecinos(self, celda):
        vecinos = []
        
        if celda - self.columnas >= 0:
            vecinos.append(celda - self.columnas) # Arriba
        
        if celda + self.columnas < self.filas * self.columnas:
            vecinos.append(celda + self.columnas) # Abajo

        if celda % self.columnas != 0:
            vecinos.append(celda - 1) # Izquierda
        
        if (celda + 1) % self.columnas != 0:
            vecinos.append(celda + 1) # Derecha

        return vecinos
    
    # Versión más simplificada de pulsar, tratando el tablero como un lista 
    # en vez de matriz con posición de celdas en modo tupla
    def pulsar(self, celda, tablero):
        tablero[celda] = self.xor(tablero[celda]) # Cambia estado celda pulsada

        # Cambio estado de los vecinos de la de la celda pulsada
        for vecino in self.vecinos(celda):
            tablero[vecino] = self.xor(tablero[vecino])
        return tablero