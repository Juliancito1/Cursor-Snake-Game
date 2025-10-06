import random
import pygame

class Comida:
    """Clase que representa la comida en el juego."""
    def __init__(self, ancho, alto, tam_celda):
        self.tam_celda = tam_celda
        self.posicion = (0, 0)
        self.nueva_posicion(ancho, alto, tam_celda, [])

    def nueva_posicion(self, ancho, alto, tam_celda, cuerpo_serpiente):
        """Genera una nueva posición para la comida, evitando la serpiente."""
        while True:
            x = random.randrange(0, ancho, tam_celda)
            y = random.randrange(0, alto, tam_celda)
            if (x, y) not in cuerpo_serpiente:
                self.posicion = (x, y)
                break

    def dibujar(self, pantalla, color, tam_celda):
        pygame.draw.rect(pantalla, color, (self.posicion[0], self.posicion[1], tam_celda, tam_celda))

