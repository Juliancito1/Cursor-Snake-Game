import json
import os

ARCHIVO_PUNTUACION = "high_scores.json"

def cargar_puntuacion_maxima():
    """Carga la puntuación máxima desde el archivo."""
    try:
        if os.path.exists(ARCHIVO_PUNTUACION):
            with open(ARCHIVO_PUNTUACION, 'r') as f:
                data = json.load(f)
                return data.get('high_score', 0)
    except (json.JSONDecodeError, FileNotFoundError):
        pass
    return 0

def guardar_puntuacion_maxima(puntuacion):
    """Guarda la puntuación máxima en el archivo."""
    try:
        data = {'high_score': puntuacion}
        with open(ARCHIVO_PUNTUACION, 'w') as f:
            json.dump(data, f)
    except Exception as e:
        print(f"Error al guardar puntuación: {e}")

