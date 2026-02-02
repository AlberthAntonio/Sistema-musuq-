# generar_sonidos.py (crear en la raíz)

import numpy as np
from scipy.io import wavfile
import os

def generar_beep(frecuencia, duracion_ms, sample_rate=44100):
    """Genera un beep sinusoidal"""
    t = np.linspace(0, duracion_ms/1000, int(sample_rate * duracion_ms/1000))
    wave = np.sin(2 * np.pi * frecuencia * t)
    
    # Aplicar fade in/out para evitar clicks
    fade_samples = int(sample_rate * 0.01)  # 10ms de fade
    fade_in = np.linspace(0, 1, fade_samples)
    fade_out = np.linspace(1, 0, fade_samples)
    
    wave[:fade_samples] *= fade_in
    wave[-fade_samples:] *= fade_out
    
    # Convertir a 16-bit PCM
    wave = (wave * 32767).astype(np.int16)
    return wave

def crear_alerta_turno_cruzado():
    """3 beeps cortos: bip-bip-bip"""
    sample_rate = 44100
    
    # Beep de 150ms
    beep = generar_beep(1000, 150, sample_rate)
    
    # Silencio de 100ms entre beeps
    silencio = np.zeros(int(sample_rate * 0.1), dtype=np.int16)
    
    # Combinar: beep-silencio-beep-silencio-beep
    audio_completo = np.concatenate([
        beep, silencio,
        beep, silencio,
        beep
    ])
    
    return audio_completo, sample_rate

def crear_alerta_error():
    """1 beep largo: biiiip"""
    sample_rate = 44100
    
    # Beep de 800ms, frecuencia más grave
    beep = generar_beep(800, 800, sample_rate)
    
    return beep, sample_rate

# Crear carpeta
os.makedirs("app/assets/sounds", exist_ok=True)

print("🎵 Generando sonidos...")

# Generar alerta de turno cruzado
print("   1. alerta_turno_cruzado.wav...")
audio, rate = crear_alerta_turno_cruzado()
wavfile.write("app/assets/sounds/alerta_turno_cruzado.wav", rate, audio)

# Generar alerta de error
print("   2. alerta_error.wav...")
audio, rate = crear_alerta_error()
wavfile.write("app/assets/sounds/alerta_error.wav", rate, audio)

print("✅ Archivos creados en: app/assets/sounds/")
print("\nPrueba los sonidos ejecutando: python test_audio.py")
