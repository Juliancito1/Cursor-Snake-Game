import pygame

class Serpiente:
    """Clase que representa la serpiente del juego."""
    def __init__(self):
        self.cuerpo = [(100, 100), (80, 100), (60, 100)]
        self.direccion = "DERECHA"
        self.crecer_pendiente = False

    def cambiar_direccion(self, nueva_direccion):
        """Cambia la dirección de la serpiente, evitando reversa directa."""
        opuestos = {"ARRIBA": "ABAJO", "ABAJO": "ARRIBA", "IZQUIERDA": "DERECHA", "DERECHA": "IZQUIERDA"}
        if nueva_direccion != opuestos.get(self.direccion):
            self.direccion = nueva_direccion

    def mover(self):
        x, y = self.cuerpo[0]
        if self.direccion == "ARRIBA":
            y -= 20
        elif self.direccion == "ABAJO":
            y += 20
        elif self.direccion == "IZQUIERDA":
            x -= 20
        elif self.direccion == "DERECHA":
            x += 20
        nueva_cabeza = (x, y)
        self.cuerpo.insert(0, nueva_cabeza)
        if self.crecer_pendiente:
            self.crecer_pendiente = False
        else:
            self.cuerpo.pop()

    def crecer(self):
        """Marca que la serpiente debe crecer en el siguiente movimiento."""
        self.crecer_pendiente = True

    def reiniciar(self):
        """Reinicia la serpiente a su estado inicial."""
        self.cuerpo = [(100, 100), (80, 100), (60, 100)]
        self.direccion = "DERECHA"
        self.crecer_pendiente = False

    def dibujar(self, pantalla, color, tam_celda):
        for (x, y) in self.cuerpo:
            pygame.draw.rect(pantalla, color, (x, y, tam_celda, tam_celda))

