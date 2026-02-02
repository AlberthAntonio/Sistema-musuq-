import customtkinter as ctk
import json  
import os    

# --- IMPORTAMOS TODAS LAS VISTAS ---
from app.ui.control_asistencia_view import AsistenciaView
from app.ui.control_justificar_view import JustificarView
from app.ui.control_rep_tardanza_view import ReporteTardanzaView
from app.ui.control_rep_asistencia_view import ReporteAsistenciaView
from app.ui.control_rep_inasistencia_view import ReporteInasistenciaView

    
from app.ui.gestion_registro_notas_view import RegistrarNotasView
from app.ui.gestion_boleta_notas_view import BoletaNotasView
from app.ui.gestion_historial_academico_view import HistorialAcademicoView

from app.ui.admin_registro_alumno_view import RegistroAlumnoView
from app.ui.admin_ver_matriculas_view import VerMatriculasView
from app.ui.admin_cursos_view import GestionCursosView
from app.ui.admin_horarios_view import GestionHorariosView
from app.ui.admin_gestion_docentes_view import GestionDocentesView

from app.ui.tesoreria_caja_view import TesoreriaView
from app.ui.tesoreria_estado_cuenta_view import EstadoCuentaView
from app.ui.tesoreria_rep_deudores_view import RepDeudoresView

from app.ui.doc_rep_listas_view import ReporteView
from app.ui.doc_carnet_view import CarnetView
from app.ui.doc_constancias_view import ConstanciasView

from app.ui.config_institucion_view import ConfigInstitucionView
from app.ui.config_usuarios_view import ConfigUsuariosView
from app.ui.config_periodo_lectivo_view import ConfigPeriodoView
from app.ui.config_sms_view import ConfigSMSView

class MainWindow(ctk.CTkFrame):
    def __init__(self, master, usuario_actual):
        super().__init__(master)
        self.usuario = usuario_actual
        
        # [OPTIMIZACIÓN] Diccionario para guardar las vistas ya cargadas
        self.vistas_cache = {} 
        self.vista_actual = None

        self.lista_submenus = []

        # Configuración del layout principal
        self.pack(fill="both", expand=True)

        # ============================================================
        #              BARRA LATERAL (SIDEBAR)
        # ============================================================
        self.sidebar = ctk.CTkFrame(self, width=250, corner_radius=0)
        self.sidebar.pack(side="left", fill="y")
        
        self.lbl_app = ctk.CTkLabel(self.sidebar, text="SISTEMA\nMUSUQ", font=("Roboto", 22, "bold"))
        self.lbl_app.pack(pady=(30, 20), padx=20)
        
        self.lbl_user = ctk.CTkLabel(self.sidebar, text=f"Hola, {self.usuario.username}", text_color="gray")
        self.lbl_user.pack(pady=(0, 20))

        # --- MENÚS (Usando la nueva función cambiar_vista) ---

        # 1. CONTROL DIARIO
        self.btn_menu_diario = self.crear_boton_menu("✅ Control Diario", lambda: self.toggle_submenu(self.fr_sub_diario))
        self.fr_sub_diario = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        self.lista_submenus.append(self.fr_sub_diario)

        self.crear_boton_submenu(self.fr_sub_diario, "• Tomar Asistencia", lambda: self.cambiar_vista(AsistenciaView))
        self.crear_boton_submenu(self.fr_sub_diario, "• Justificar Faltas", lambda: self.cambiar_vista(JustificarView))
        self.crear_boton_submenu(self.fr_sub_diario, "• Rep. Tardanzas", lambda: self.cambiar_vista(ReporteTardanzaView))
        self.crear_boton_submenu(self.fr_sub_diario, "• Rep. Asistencia", lambda: self.cambiar_vista(ReporteAsistenciaView))
        self.crear_boton_submenu(self.fr_sub_diario, "• Rep. Inasistencias", lambda: self.cambiar_vista(ReporteInasistenciaView))

        # 2. GESTIÓN ACADÉMICA
        self.btn_menu_academico = self.crear_boton_menu("🎓 Gestión Académica", lambda: self.toggle_submenu(self.fr_sub_academico))
        self.fr_sub_academico = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        self.lista_submenus.append(self.fr_sub_academico)

        self.crear_boton_submenu(self.fr_sub_academico, "• Registrar Notas", lambda: self.cambiar_vista(RegistrarNotasView))
        self.crear_boton_submenu(self.fr_sub_academico, "• Boleta de Notas", lambda: self.cambiar_vista(BoletaNotasView))
        self.crear_boton_submenu(self.fr_sub_academico, "• Historial/Récord", lambda: self.cambiar_vista(HistorialAcademicoView))

        # 3. ADMINISTRACIÓN
        self.btn_menu_admin = self.crear_boton_menu("📚 Administración", lambda: self.toggle_submenu(self.fr_sub_admin))
        self.fr_sub_admin = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        self.lista_submenus.append(self.fr_sub_admin)

        self.crear_boton_submenu(self.fr_sub_admin, "• Nueva Matrícula", lambda: self.cambiar_vista(RegistroAlumnoView))
        self.crear_boton_submenu(self.fr_sub_admin, "• Ver Matriculas", lambda: self.cambiar_vista(VerMatriculasView))
        self.crear_boton_submenu(self.fr_sub_admin, "• Cursos", lambda: self.cambiar_vista(GestionCursosView))
        self.crear_boton_submenu(self.fr_sub_admin, "• Horarios", lambda: self.cambiar_vista(GestionHorariosView))
        self.crear_boton_submenu(self.fr_sub_admin, "• Gestión Docentes", lambda: self.cambiar_vista(GestionDocentesView))

        # 4. TESORERÍA
        self.btn_menu_tesoreria = self.crear_boton_menu("💰 Tesorería", lambda: self.toggle_submenu(self.fr_sub_tesoreria))
        self.fr_sub_tesoreria = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        self.lista_submenus.append(self.fr_sub_tesoreria)
        
        self.crear_boton_submenu(self.fr_sub_tesoreria, "• Caja y Pagos", lambda: self.cambiar_vista(TesoreriaView))
        self.crear_boton_submenu(self.fr_sub_tesoreria, "• Estado de Cuenta", lambda: self.cambiar_vista(EstadoCuentaView))
        self.crear_boton_submenu(self.fr_sub_tesoreria, "• Rep. Deudores", lambda: self.cambiar_vista(RepDeudoresView))

        # 5. DOCUMENTOS
        self.btn_menu_docs = self.crear_boton_menu("🖨️ Documentos", lambda: self.toggle_submenu(self.fr_sub_docs))
        self.fr_sub_docs = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        self.lista_submenus.append(self.fr_sub_docs)

        self.crear_boton_submenu(self.fr_sub_docs, "• Listas de Clase", lambda: self.cambiar_vista(ReporteView))
        self.crear_boton_submenu(self.fr_sub_docs, "• Carnets", lambda: self.cambiar_vista(CarnetView))
        self.crear_boton_submenu(self.fr_sub_docs, "• Constancias", lambda: self.cambiar_vista(ConstanciasView))

        # 6. CONFIGURACIÓN
        self.btn_menu_config = self.crear_boton_menu("⚙️ Configuración", lambda: self.toggle_submenu(self.fr_sub_config))
        self.fr_sub_config = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        self.lista_submenus.append(self.fr_sub_config)

        self.crear_boton_submenu(self.fr_sub_config, "• Institución", lambda: self.cambiar_vista(ConfigInstitucionView))
        self.crear_boton_submenu(self.fr_sub_config, "• Usuarios", lambda: self.cambiar_vista(ConfigUsuariosView))
        self.crear_boton_submenu(self.fr_sub_config, "• Periodo Lectivo", lambda: self.cambiar_vista(ConfigPeriodoView))
        self.crear_boton_submenu(self.fr_sub_config, "• SMS", lambda: self.cambiar_vista(ConfigSMSView))

        # SALIR
        self.btn_salir = ctk.CTkButton(self.sidebar, text="Cerrar Sesión", fg_color="#c0392b", hover_color="#e74c3c", 
                                       command=master.cerrar_sesion)
        self.btn_salir.pack(side="bottom", pady=30, padx=20, fill="x")

        # ============================================================
        #           ÁREA DE CONTENIDO PRINCIPAL
        # ============================================================
        self.content_area = ctk.CTkFrame(self, fg_color="transparent")
        self.content_area.pack(side="right", fill="both", expand=True, padx=20, pady=20)
        
        # Pantalla inicial
        #self.mostrar_bienvenida()
        
        self.mostrar_dashboard()

        # Restaurar sesión anterior (si existe)
        self.after(100, self.restaurar_estado)

    # ============================================================
    #                 NUEVA LÓGICA DE NAVEGACIÓN (CACHÉ)
    # ============================================================
    def mostrar_dashboard(self):
        """Mostrar dashboard como vista inicial"""
        from app.ui.dashboard_view import DashboardView
        
        # Limpiar área de contenido
        for widget in self.content_area.winfo_children():
            widget.pack_forget()
        
        # Crear dashboard
        dashboard = DashboardView(self.content_area, self.usuario)
        dashboard.pack(fill="both", expand=True)
        
        # Guardar en cache
        self.vistas_cache[DashboardView] = dashboard


    def cambiar_vista(self, clase_vista):
        """
        Cambia la vista principal usando caché.
        1. Oculta la vista actual.
        2. Verifica si la nueva vista ya existe en memoria.
        3. Si no existe, la crea. Si existe, la muestra.
        """
        # 1. Ocultar todos los widgets del área de contenido (NO DESTRUIR)
        for widget in self.content_area.winfo_children():
            widget.pack_forget()

        # 2. Guardar ubicación actual para la próxima sesión
        self.guardar_ubicacion(clase_vista.__name__)

        # 3. Lógica de Caché / Singleton
        if clase_vista not in self.vistas_cache:
            # Si no existe, creamos la instancia
            # print(f"✨ Creando nueva instancia de: {clase_vista.__name__}")
            try:
                nueva_instancia = clase_vista(self.content_area)
                self.vistas_cache[clase_vista] = nueva_instancia
            except Exception as e:
                print(f"Error cargando vista {clase_vista.__name__}: {e}")
                return
        
        # 4. Mostrar la vista
        self.vista_actual = self.vistas_cache[clase_vista]
        self.vista_actual.pack(fill="both", expand=True)

        # [OPCIONAL] Refrescar datos automáticamente al mostrar
        # Si la vista tiene un método 'actualizar', 'buscar' o 'cargar...', lo llamamos.
        if hasattr(self.vista_actual, 'actualizar'):
             self.vista_actual.actualizar()
        elif hasattr(self.vista_actual, 'buscar'): 
             self.vista_actual.buscar()
        elif hasattr(self.vista_actual, 'cargar_tabla_asistencias_hoy'):
             self.vista_actual.cargar_tabla_asistencias_hoy()

    # ============================================================
    #                 MÉTODOS AUXILIARES
    # ============================================================

    def limpiar_contenido(self):
        """Versión ligera: Solo oculta widgets, usada por bienvenida y pendientes"""
        for widget in self.content_area.winfo_children():
            widget.pack_forget()

    def mostrar_bienvenida(self):
        self.limpiar_contenido()
        lbl = ctk.CTkLabel(self.content_area, text=f"Bienvenido al Sistema, {self.usuario.nombre_completo}", font=("Roboto", 24))
        lbl.pack(pady=40)
        ctk.CTkLabel(self.content_area, text="Selecciona una opción del menú lateral.", text_color="gray").pack()

    def funcion_pendiente(self):
        self.limpiar_contenido()
        ctk.CTkLabel(self.content_area, text="🛠️ Esta funcionalidad está en desarrollo", font=("Roboto", 20)).pack(pady=50)

    def crear_boton_menu(self, texto, command):
        btn = ctk.CTkButton(self.sidebar, text=texto, font=("Roboto", 14, "bold"), anchor="w", 
                            fg_color="transparent", text_color=("gray10", "gray90"), 
                            hover_color=("gray70", "gray30"), height=40, command=command)
        btn.pack(fill="x", padx=10, pady=2)
        return btn

    def crear_boton_submenu(self, parent, texto, command):
        btn = ctk.CTkButton(parent, text=texto, font=("Roboto", 12), anchor="w", 
                            fg_color="transparent", text_color=("gray40", "gray60"), 
                            hover_color=("gray80", "gray25"), height=30, command=command)
        btn.pack(fill="x", padx=30, pady=0)
        return btn

    def toggle_submenu(self, frame_seleccionado):
        ya_estaba_visible = frame_seleccionado.winfo_viewable()
        for frame in self.lista_submenus:
            frame.pack_forget()
        
        if not ya_estaba_visible:
            mapa = {
                self.fr_sub_admin: self.btn_menu_admin,
                self.fr_sub_academico: self.btn_menu_academico,
                self.fr_sub_tesoreria: self.btn_menu_tesoreria,
                self.fr_sub_diario: self.btn_menu_diario,
                self.fr_sub_docs: self.btn_menu_docs,
                self.fr_sub_config: self.btn_menu_config
            }
            boton_padre = mapa.get(frame_seleccionado)
            if boton_padre:
                frame_seleccionado.pack(after=boton_padre, fill="x", pady=0)

    def guardar_ubicacion(self, nombre_funcion):
        try:
            with open("estado_sesion.json", "w") as f:
                json.dump({"ultima_vista": nombre_funcion}, f)
        except: pass

    def restaurar_estado(self):
        if os.path.exists("estado_sesion.json"):
            try:
                with open("estado_sesion.json", "r") as f:
                    data = json.load(f)
                    nombre_clase_str = data.get("ultima_vista")
                    
                    # Buscamos la clase en las variables globales
                    clase_encontrada = globals().get(nombre_clase_str)
                    
                    if clase_encontrada:
                        print(f"🔄 Restaurando sesión en: {nombre_clase_str}")
                        self.cambiar_vista(clase_encontrada)
            except Exception as e:
                print(f"Error restaurando sesión: {e}")