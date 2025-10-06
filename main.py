import pygame
import sys
import time
from core.snake import Serpiente
from core.food import Comida
import random
from utils.score import cargar_puntuacion_maxima, guardar_puntuacion_maxima
import pygame.mixer

pygame.init()

# Configuración pantalla
ANCHO, ALTO = 600, 400
TAM_CELDA = 20
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Snake Game 🐍")

# Colores
NEGRO = (0, 0, 0)
VERDE = (0, 255, 0)
ROJO = (255, 0, 0)
AMARILLO = (255, 255, 0)

reloj = pygame.time.Clock()

def seleccionar_dificultad():
    opciones = [
        ("Fácil", 7),
        ("Normal", 12),
        ("Difícil", 18)
    ]
    fuente = pygame.font.Font(None, 48)
    fuente_peq = pygame.font.Font(None, 28)
    seleccion = 0
    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP:
                    seleccion = (seleccion - 1) % len(opciones)
                elif evento.key == pygame.K_DOWN:
                    seleccion = (seleccion + 1) % len(opciones)
                elif evento.key == pygame.K_RETURN or evento.key == pygame.K_SPACE:
                    return opciones[seleccion][1]
        pantalla.fill((0,0,0))
        texto = fuente.render("Selecciona dificultad", True, (0,255,0))
        pantalla.blit(texto, (ANCHO//2 - texto.get_width()//2, 60))
        for i, (nombre, _) in enumerate(opciones):
            color = (255,255,0) if i == seleccion else (200,200,200)
            t = fuente_peq.render(nombre, True, color)
            pantalla.blit(t, (ANCHO//2 - t.get_width()//2, 150 + i*50))
        pygame.display.update()
        reloj.tick(15)

def bucle_juego(fps=10):
    serpiente = Serpiente()
    comida = Comida(ANCHO, ALTO, TAM_CELDA)
    puntuacion = 0
    # Nueva funcionalidad: obstáculos
    num_obstaculos = 5
    obstaculos = []
    for _ in range(num_obstaculos):
        while True:
            pos = (random.randrange(0, ANCHO, TAM_CELDA), random.randrange(0, ALTO, TAM_CELDA))
            if pos not in serpiente.cuerpo and pos != comida.posicion:
                obstaculos.append(pos)
                break
    # Cargar sonidos
    sonido_ambiente = pygame.mixer.Sound('utils/sounds/snake_ambiente.wav')
    sonido_comer = pygame.mixer.Sound('utils/sounds/snake_comer.wav')
    sonido_choque = pygame.mixer.Sound('utils/sounds/snake_choque.wav')
    sonido_ambiente.play(loops=-1)
    juego_activo = True
    while juego_activo:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                sonido_ambiente.stop()
                pygame.quit()
                sys.exit()
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_UP]:
            serpiente.cambiar_direccion("ARRIBA")
        if teclas[pygame.K_DOWN]:
            serpiente.cambiar_direccion("ABAJO")
        if teclas[pygame.K_LEFT]:
            serpiente.cambiar_direccion("IZQUIERDA")
        if teclas[pygame.K_RIGHT]:
            serpiente.cambiar_direccion("DERECHA")
        serpiente.mover()
        # Colisión con comida
        if serpiente.cuerpo[0] == comida.posicion:
            serpiente.crecer()
            comida.nueva_posicion(ANCHO, ALTO, TAM_CELDA, serpiente.cuerpo + obstaculos)
            puntuacion += 1
            sonido_comer.play()
        # Colisión con obstáculos
        if serpiente.cuerpo[0] in obstaculos:
            sonido_choque.play()
            pygame.time.delay(700)
            break
        # Colisión con límites
        x, y = serpiente.cuerpo[0]
        if x < 0 or x >= ANCHO or y < 0 or y >= ALTO:
            sonido_choque.play()
            pygame.time.delay(700)
            break
        # Colisión consigo mismo
        if serpiente.cuerpo[0] in serpiente.cuerpo[1:]:
            sonido_choque.play()
            pygame.time.delay(700)
            break
        pantalla.fill(NEGRO)
        serpiente.dibujar(pantalla, VERDE, TAM_CELDA)
        comida.dibujar(pantalla, ROJO, TAM_CELDA)
        # Dibujar obstáculos
        for obs in obstaculos:
            pygame.draw.rect(pantalla, AMARILLO, (obs[0], obs[1], TAM_CELDA, TAM_CELDA))
        # Mostrar puntuación actual
        fuente = pygame.font.Font(None, 36)
        texto_punt = fuente.render(f"Puntuación: {puntuacion}", True, VERDE)
        pantalla.blit(texto_punt, (10, 10))
        pygame.display.update()
        reloj.tick(fps)
    sonido_ambiente.stop()
    return puntuacion

def mostrar_pantalla_game_over(puntuacion):
    """Muestra la pantalla de Game Over con opción de reiniciar"""
    fuente = pygame.font.Font(None, 36)
    fuente_peq = pygame.font.Font(None, 24)
    # Cargar y verificar puntuación máxima
    record = cargar_puntuacion_maxima()
    nuevo_record = puntuacion > record
    if nuevo_record:
        guardar_puntuacion_maxima(puntuacion)
        record = puntuacion
    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_r or evento.key == pygame.K_SPACE:
                    return True  # Reiniciar juego
                elif evento.key == pygame.K_q or evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
        pantalla.fill(NEGRO)
        # Texto Game Over
        texto_game_over = fuente.render("GAME OVER!", True, ROJO)
        rect_game_over = texto_game_over.get_rect(center=(ANCHO//2, ALTO//2 - 80))
        pantalla.blit(texto_game_over, rect_game_over)
        # Puntuación actual
        texto_punt = fuente.render(f"Puntuación: {puntuacion}", True, VERDE)
        rect_punt = texto_punt.get_rect(center=(ANCHO//2, ALTO//2 - 40))
        pantalla.blit(texto_punt, rect_punt)
        # Puntuación máxima
        texto_record = fuente.render(f"Récord: {record}", True, AMARILLO)
        rect_record = texto_record.get_rect(center=(ANCHO//2, ALTO//2))
        pantalla.blit(texto_record, rect_record)
        # Mensaje de nuevo récord
        if nuevo_record:
            texto_nuevo = fuente_peq.render("¡NUEVO RÉCORD!", True, AMARILLO)
            rect_nuevo = texto_nuevo.get_rect(center=(ANCHO//2, ALTO//2 + 30))
            pantalla.blit(texto_nuevo, rect_nuevo)
        # Instrucciones
        texto_reiniciar = fuente_peq.render("Presiona R o ESPACIO para reiniciar", True, VERDE)
        rect_reiniciar = texto_reiniciar.get_rect(center=(ANCHO//2, ALTO//2 + 60))
        pantalla.blit(texto_reiniciar, rect_reiniciar)
        texto_salir = fuente_peq.render("Presiona Q o ESC para salir", True, VERDE)
        rect_salir = texto_salir.get_rect(center=(ANCHO//2, ALTO//2 + 85))
        pantalla.blit(texto_salir, rect_salir)
        pygame.display.update()
        reloj.tick(10)

def mostrar_pantalla_inicio():
    """Muestra la pantalla de inicio con el récord actual"""
    fuente = pygame.font.Font(None, 48)
    fuente_med = pygame.font.Font(None, 36)
    fuente_peq = pygame.font.Font(None, 24)
    record = cargar_puntuacion_maxima()
    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE or evento.key == pygame.K_RETURN:
                    return True  # Iniciar juego
                elif evento.key == pygame.K_q or evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
        pantalla.fill(NEGRO)
        # Título del juego
        texto_titulo = fuente.render("SNAKE GAME 🐍", True, VERDE)
        rect_titulo = texto_titulo.get_rect(center=(ANCHO//2, ALTO//2 - 80))
        pantalla.blit(texto_titulo, rect_titulo)
        # Récord actual
        if record > 0:
            texto_record = fuente_med.render(f"Récord actual: {record}", True, AMARILLO)
            rect_record = texto_record.get_rect(center=(ANCHO//2, ALTO//2 - 20))
            pantalla.blit(texto_record, rect_record)
        # Instrucciones
        texto_inicio = fuente_peq.render("Presiona ESPACIO o ENTER para comenzar", True, VERDE)
        rect_inicio = texto_inicio.get_rect(center=(ANCHO//2, ALTO//2 + 30))
        pantalla.blit(texto_inicio, rect_inicio)
        texto_salir = fuente_peq.render("Presiona Q o ESC para salir", True, VERDE)
        rect_salir = texto_salir.get_rect(center=(ANCHO//2, ALTO//2 + 60))
        pantalla.blit(texto_salir, rect_salir)
        texto_controles = fuente_peq.render("Usa las flechas para mover la serpiente", True, (200, 200, 200))
        rect_controles = texto_controles.get_rect(center=(ANCHO//2, ALTO//2 + 100))
        pantalla.blit(texto_controles, rect_controles)
        pygame.display.update()
        reloj.tick(10)

if __name__ == "__main__":
    mostrar_pantalla_inicio()
    while True:
        fps = seleccionar_dificultad()
        punt = bucle_juego(fps)
        if not mostrar_pantalla_game_over(punt):
            break
