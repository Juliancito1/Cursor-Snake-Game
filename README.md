# Snake Game 🐍

Juego clásico de la serpiente hecho en Python con Pygame.

## Estructura del proyecto

```
Snake-cursor/
│
├── core/
│   ├── __init__.py
│   ├── snake.py      # Lógica de la serpiente
│   └── food.py       # Lógica de la comida
│
├── utils/
│   ├── __init__.py
│   └── score.py      # Manejo de puntuaciones
│
├── main.py           # Entrada principal del juego
├── high_scores.json  # Archivo de puntuación máxima
└── README.md         # Este archivo
```

## Cómo ejecutar

1. Instala las dependencias:
   ```bash
   pip install pygame
   ```
2. Ejecuta el juego:
   ```bash
   python main.py
   ```

## Novedades

- Ahora puedes elegir el nivel de dificultad antes de jugar (Fácil, Normal, Difícil).
- El juego incluye obstáculos aleatorios: ¡evítalos o perderás!

## Controles

- Flechas: Mover la serpiente
- Espacio/Enter: Iniciar o reiniciar / Seleccionar dificultad
- Q/Esc: Salir

¡Disfruta y trata de superar tu récord!
