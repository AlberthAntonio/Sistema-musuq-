import sys
import time
import subprocess
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# CONFIGURACIÓN: Pon aquí el nombre de tu archivo principal
ARCHIVO_PRINCIPAL = "main.py" 

class Recargador(FileSystemEventHandler):
    def __init__(self, script):
        self.script = script
        self.proceso = None
        self.iniciar_app()

    def iniciar_app(self):
        # Si ya hay un proceso corriendo, lo "mata" para reiniciar
        if self.proceso:
            try:
                self.proceso.kill()
            except:
                pass
        
        print(f"🔄 (Re)Iniciando aplicación...")
        # Lanza el proceso principal en segundo plano
        self.proceso = subprocess.Popen([sys.executable, self.script])

    def on_modified(self, event):
        # Si el archivo modificado es un .py, reiniciamos
        if event.src_path.endswith(".py"):
            # Pequeña pausa para asegurar que el guardado del editor terminó
            time.sleep(0.1) 
            self.iniciar_app()

if __name__ == "__main__":
    path = "." # Carpeta actual
    event_handler = Recargador(ARCHIVO_PRINCIPAL)
    observer = Observer()
    observer.schedule(event_handler, path, recursive=True)
    observer.start()
    
    print(f"👀 Observando cambios en archivos Python...")
    print("Presiona Ctrl+C para detener.")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        if event_handler.proceso:
            event_handler.proceso.kill()
    observer.join()