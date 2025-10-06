from pydub import AudioSegment
import os

# Carpeta donde están los sonidos
sound_folder = os.path.dirname(__file__)

# Lista de archivos de sonido
sound_files = [
    'snake_ambiente.wav',
    'snake_choque.wav',
    'snake_comer.wav'
]

# Cuántos decibelios bajar (por ejemplo, -10 dB)
VOLUME_REDUCTION_DB = -10

for sound_file in sound_files:
    path = os.path.join(sound_folder, sound_file)
    if os.path.exists(path):
        audio = AudioSegment.from_wav(path)
        quieter = audio + VOLUME_REDUCTION_DB
        quieter.export(path, format='wav')
        print(f'Volumen reducido: {sound_file}')
    else:
        print(f'No encontrado: {sound_file}')
