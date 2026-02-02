import customtkinter as ctk
import sys
import os

# Agregamos impresiones para depurar importaciones
print("➡️ Importando módulos del sistema...")
try:
    from app.database import init_db
    from app.controllers.auth_controller import AuthController
    from app.ui.login_window import LoginWindow
    from app.ui.main_window import MainWindow
    print("✅ Módulos importados correctamente.")
except Exception as e:
    print(f"❌ Error al importar módulos: {e}")
    sys.exit(1)

# ==========================================
# CONFIGURACIÓN
# ==========================================
MODO_DESARROLLO = False # Cambia a True si quieres saltar el login para probar

class UsuarioPrueba:
    """Simula un usuario admin para desarrollo"""
    def __init__(self):
        self.username = "admin_dev"
        self.nombre_completo = "Super Admin Dev"
        self.id = 1
        self.rol = "admin" 

# Configuración global de apariencia
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue") 

class MainApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # 1. Configuración de Ventana
        print("➡️ Configurando ventana principal...")
        self.title("Sistema de Asistencia Pro v1.0")
        self.geometry("1200x700") # Tamaño un poco más estándar
        self.minsize(800, 600)
        
        # 2. Inicialización de Base de Datos (Con manejo de errores)
        print("➡️ Conectando a la base de datos...")
        try:
            init_db() # Aquí se crean las tablas
            print("✅ Tablas verificadas/creadas.")
            
            print("➡️ Verificando usuario administrador...")
            AuthController().inicializar_admin() # Aquí se crea el admin
            print("✅ Administrador verificado.")
            
        except Exception as e:
            print(f"\n❌ ERROR CRÍTICO DE BASE DE DATOS: {e}")
            print("SUGERENCIA: Cierra programas como 'DB Browser' si tienes el archivo abierto.\n")
            # Mostramos el error en una ventana emergente nativa si es posible
            import tkinter.messagebox
            tkinter.messagebox.showerror("Error de Base de Datos", f"No se pudo conectar a la BD:\n{e}")
            self.destroy()
            return

        # 3. Decisión de Inicio
        if MODO_DESARROLLO:
            print("🚀 MODO DESARROLLO ACTIVADO: Saltando Login...")
            self.iniciar_directo()
        else:
            print("➡️ Iniciando pantalla de Login...")
            self.mostrar_login()

    def iniciar_directo(self):
        """Carga el dashboard directamente"""
        self._limpiar_vista()
        usuario_fake = UsuarioPrueba()
        self.dashboard_view = MainWindow(self, usuario_actual=usuario_fake)
        self.dashboard_view.pack(fill="both", expand=True) # IMPORTANTE: pack aquí
    
    def mostrar_login(self):
        self._limpiar_vista()
        # LoginWindow se encarga de posicionarse con place()
        self.login_view = LoginWindow(self, on_login_success=self.mostrar_dashboard)

    def mostrar_dashboard(self, usuario):
        print(f"✅ Acceso concedido a: {usuario.username}")
        self._limpiar_vista()
        # MainWindow necesita ser empaquetada
        self.dashboard_view = MainWindow(self, usuario_actual=usuario)
        self.dashboard_view.pack(fill="both", expand=True)

    def cerrar_sesion(self):
        if MODO_DESARROLLO:
            print("🔒 Cerrar sesión deshabilitado en modo DEV")
        else:
            self.mostrar_login()

    def _limpiar_vista(self):
        """Elimina los widgets hijos (limpia la pantalla)"""
        for widget in self.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    print("🚀 Arrancando aplicación...")
    app = MainApp()
    try:
        app.mainloop()
    except KeyboardInterrupt:
        print("\n👋 Aplicación cerrada por el usuario.")