# Archivo: visualizar_asistencia.py (Guardar en la raíz del proyecto)
import customtkinter as ctk
from app.database import init_db
from app.ui.control_asistencia_view import AsistenciaView

# Configuración inicial de CustomTkinter
ctk.set_appearance_mode("#5A5FF3")
ctk.set_default_color_theme("blue")

class TestWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Configuración de ventana de prueba
        self.title("Modo de Prueba Visual - Asistencia")
        self.geometry("1100x700")
        
        # Inicializamos la base de datos por si no existe
        print("Conectando base de datos...")
        init_db()

        # Cargamos la vista de Asistencia ocupando toda la ventana
        print("Cargando AsistenciaView...")
        self.vista = AsistenciaView(self)
        self.vista.pack(fill="both", expand=True)

if __name__ == "__main__":
    app = TestWindow()
    app.mainloop()