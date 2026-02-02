# test_audio.py (crear en la raíz del proyecto)

from app.utils.audio_helper import AudioHelper
import time

print("=" * 50)
print("TEST DE SISTEMA DE AUDIO")
print("=" * 50)

audio = AudioHelper()

# Ejecutar pruebas
audio.test_sonidos()

print("\n" + "=" * 50)
print("Si escuchaste los beeps, ¡todo funciona!")
print("=" * 50)
