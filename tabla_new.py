import customtkinter as ctk

# --- CONFIGURACIÓN DE COLORES Y TEMA ---
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue")

# Paleta Personalizada (Estilo Dark Premium)
COLOR_BG_MAIN = "#1a1a1a"       # Fondo ultra oscuro
COLOR_PANEL = "#2d2d2d"         # Paneles laterales/tarjetas
COLOR_TABLE_HEADER = "#383838"  # Cabecera de tabla
COLOR_ROW_ODD = "#2d2d2d"       # Fila impar
COLOR_ROW_EVEN = "#333333"      # Fila par (sutilmente más clara)

# Colores de Acento (Vibrantes)
COLOR_PUNTUAL = "#00b894"  # Esmeralda / Turquesa
COLOR_TARDANZA = "#f39c12" # Ámbar / Naranja
COLOR_FALTA = "#e74c3c"    # Rojo Coral / Carmesí
COLOR_ASIST = "#0984e3"    # Azul Eléctrico

class DashboardAsistenciaPro(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Sistema de Asistencia - Dark Premium")
        self.geometry("1100x700")
        self.configure(fg_color=COLOR_BG_MAIN) # Fondo general

        # Configuración de Grid Principal
        self.grid_columnconfigure(1, weight=1) # El panel derecho se expande
        self.grid_rowconfigure(0, weight=1)

        # ===============================================================
        # 1. PANEL LATERAL (IZQUIERDA)
        # ===============================================================
        self.sidebar = ctk.CTkFrame(self, fg_color=COLOR_PANEL, corner_radius=0, width=280)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.pack_propagate(False) # Congelar ancho

        # --- Título ---
        ctk.CTkLabel(self.sidebar, text="ASISTENCIA PRO", font=("Roboto", 20, "bold"), text_color="white").pack(pady=(30, 20))

        # --- Buscador Moderno ---
        self.fr_search = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        self.fr_search.pack(fill="x", padx=20, pady=10)
        ctk.CTkLabel(self.fr_search, text="Buscar Alumno", font=("Roboto", 12), text_color="gray").pack(anchor="w")
        
        # Input Visual (Frame redondeado + Entry transparente)
        self.search_box = ctk.CTkFrame(self.fr_search, fg_color="#404040", corner_radius=20, height=40)
        self.search_box.pack(fill="x", pady=5)
        self.search_box.pack_propagate(False)
        
        ctk.CTkLabel(self.search_box, text="🔍", font=("Arial", 14)).pack(side="left", padx=(15, 5))
        self.entry_search = ctk.CTkEntry(self.search_box, placeholder_text="Nombre o Código...", 
                                         border_width=0, fg_color="transparent", text_color="white")
        self.entry_search.pack(side="left", fill="both", expand=True)

        # --- Info del Alumno (Card) ---
        self.info_card = ctk.CTkFrame(self.sidebar, fg_color="#3a3a3a", corner_radius=10)
        self.info_card.pack(fill="x", padx=20, pady=20)
        
        # Perfil Simulado
        ctk.CTkLabel(self.info_card, text="👤", font=("Arial", 40)).pack(pady=(15,0))
        ctk.CTkLabel(self.info_card, text="Juan Pérez", font=("Roboto", 16, "bold"), text_color="white").pack(pady=(5,0))
        
        # Datos Grid
        info_grid = ctk.CTkFrame(self.info_card, fg_color="transparent")
        info_grid.pack(fill="x", pady=15, padx=10)
        
        self.crear_dato_perfil(info_grid, "🆔 CÓDIGO", "2023-1045", 0, 0)
        self.crear_dato_perfil(info_grid, "🎓 GRUPO", "Ing-A1", 0, 1)

        # Spacer
        ctk.CTkLabel(self.sidebar, text="").pack(expand=True)

        # --- Botón Descarga PDF ---
        self.btn_pdf = ctk.CTkButton(self.sidebar, text="📄  DESCARGAR REPORTE", 
                                     font=("Roboto", 13, "bold"),
                                     fg_color="#c0392b", hover_color="#e74c3c", # Rojo Premium
                                     height=45, corner_radius=25)
        self.btn_pdf.pack(fill="x", padx=20, pady=30)


        # ===============================================================
        # 2. DASHBOARD PRINCIPAL (DERECHA)
        # ===============================================================
        self.main_panel = ctk.CTkFrame(self, fg_color="transparent")
        self.main_panel.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

        # --- A) Tarjetas de Métricas (Top) ---
        self.metrics_container = ctk.CTkFrame(self.main_panel, fg_color="transparent")
        self.metrics_container.pack(fill="x", pady=(0, 20))

        # Grid de 4 columnas para las tarjetas
        self.metrics_container.columnconfigure((0,1,2,3), weight=1)

        # Crear las 4 tarjetas
        self.crear_tarjeta_metrica(0, "PUNTUALES", "12", "⏰", COLOR_PUNTUAL)
        self.crear_tarjeta_metrica(1, "TARDANZAS", "3", "⏳", COLOR_TARDANZA)
        self.crear_tarjeta_metrica(2, "FALTAS", "1", "❌", COLOR_FALTA)
        self.crear_tarjeta_metrica(3, "% ASISTENCIA", "85%", "📈", COLOR_ASIST, is_progress=True)

        # --- B) Tabla de Asistencia (Bottom) ---
        self.container_tabla = ctk.CTkFrame(self.main_panel, fg_color=COLOR_PANEL, corner_radius=10)
        self.container_tabla.pack(fill="both", expand=True)

        # 1. Cabecera de Tabla (Fija)
        self.crear_cabecera_tabla()

        # 2. Cuerpo de Tabla (Scrolleable)
        self.scroll_tabla = ctk.CTkScrollableFrame(self.container_tabla, fg_color="transparent")
        self.scroll_tabla.pack(fill="both", expand=True, padx=5, pady=5)

        # 3. Estado Vacío (Overlay) - Inicialmente visible
        self.empty_state = ctk.CTkFrame(self.scroll_tabla, fg_color="transparent")
        self.empty_state.pack(fill="both", expand=True, pady=80)
        
        ctk.CTkLabel(self.empty_state, text="📅", font=("Arial", 60)).pack(pady=10)
        ctk.CTkLabel(self.empty_state, text="No hay registros para mostrar", 
                     font=("Roboto", 18, "bold"), text_color="gray").pack()
        ctk.CTkLabel(self.empty_state, text="Seleccione un alumno o cambie las fechas", 
                     font=("Roboto", 14), text_color="gray50").pack()

        # Botones de prueba (Solo para demostración)
        self.crear_botones_demo()

    # ------------------------------------------------------------------
    # MÉTODOS AUXILIARES DE DISEÑO
    # ------------------------------------------------------------------

    def crear_dato_perfil(self, parent, titulo, valor, r, c):
        f = ctk.CTkFrame(parent, fg_color="transparent")
        f.grid(row=r, column=c, sticky="ew", padx=5)
        ctk.CTkLabel(f, text=titulo, font=("Roboto", 10, "bold"), text_color="gray").pack(anchor="w")
        ctk.CTkLabel(f, text=valor, font=("Roboto", 12), text_color="white").pack(anchor="w")

    def crear_tarjeta_metrica(self, col_index, titulo, valor, icono, color, is_progress=False):
        # Card Container con borde de color inferior (simula acento)
        card = ctk.CTkFrame(self.metrics_container, fg_color=COLOR_PANEL, corner_radius=10)
        card.grid(row=0, column=col_index, sticky="ew", padx=5)
        
        # Icono grande de fondo (sutil)
        ctk.CTkLabel(card, text=icono, font=("Arial", 40), text_color="#363636").place(relx=0.85, rely=0.5, anchor="center")

        # Contenido
        content = ctk.CTkFrame(card, fg_color="transparent")
        content.pack(fill="both", padx=15, pady=15)

        ctk.CTkLabel(content, text=titulo, font=("Roboto", 11, "bold"), text_color=color).pack(anchor="w")
        ctk.CTkLabel(content, text=valor, font=("Roboto", 28, "bold"), text_color="white").pack(anchor="w", pady=(0, 5))

        if is_progress:
            # Barra de progreso decorativa para el %
            prog = ctk.CTkProgressBar(content, width=100, height=6, progress_color=color, fg_color="#404040")
            prog.pack(anchor="w", pady=5)
            prog.set(0.85) # 85%
        else:
            # Pequeña línea decorativa
            ctk.CTkFrame(content, height=2, width=30, fg_color=color).pack(anchor="w", pady=5)

    def crear_cabecera_tabla(self):
        # Cabecera oscura y prominente
        header = ctk.CTkFrame(self.container_tabla, height=45, fg_color=COLOR_TABLE_HEADER, corner_radius=10)
        header.pack(fill="x", padx=5, pady=(5,0))
        
        cols = ["FECHA", "DÍA SEMANA", "HORA ENTRADA", "ESTADO"]
        # Pesos para las columnas (Grid visual)
        # Usamos pack con expand para simular columnas
        for col in cols:
            ctk.CTkLabel(header, text=col, font=("Roboto", 12, "bold"), text_color="white").pack(side="left", expand=True, fill="x")

    # ------------------------------------------------------------------
    # LÓGICA DE DATOS (Simulación)
    # ------------------------------------------------------------------

    def mostrar_datos_demo(self):
        # 1. Limpiar estado vacío
        self.empty_state.pack_forget()
        
        # 2. Limpiar filas anteriores si hay
        for widget in self.scroll_tabla.winfo_children():
            if widget != self.empty_state: widget.destroy()

        # 3. Generar filas
        datos = [
            ("25/10/2025", "Lunes", "07:55 AM", "Puntual", COLOR_PUNTUAL, "✅"),
            ("26/10/2025", "Martes", "08:05 AM", "Tardanza", COLOR_TARDANZA, "⏳"),
            ("27/10/2025", "Miércoles", "--:--", "Falta", COLOR_FALTA, "❌"),
            ("28/10/2025", "Jueves", "07:50 AM", "Puntual", COLOR_PUNTUAL, "✅"),
            ("29/10/2025", "Viernes", "08:00 AM", "Puntual", COLOR_PUNTUAL, "✅"),
            ("01/11/2025", "Lunes", "08:15 AM", "Tardanza", COLOR_TARDANZA, "⏳"),
        ]

        for i, (fecha, dia, hora, estado, color_st, icon) in enumerate(datos):
            # Alternancia de color (Zebra)
            bg_row = COLOR_ROW_ODD if i % 2 == 0 else COLOR_ROW_EVEN
            
            row = ctk.CTkFrame(self.scroll_tabla, fg_color=bg_row, corner_radius=5, height=40)
            row.pack(fill="x", pady=2)
            
            # Celdas (mismo orden que cabecera)
            # Truco: Usar frames transparentes internos para alinear
            ctk.CTkLabel(row, text=fecha, text_color="white").pack(side="left", expand=True)
            ctk.CTkLabel(row, text=dia, text_color="gray").pack(side="left", expand=True)
            ctk.CTkLabel(row, text=hora, text_color="white", font=("Roboto Mono",12)).pack(side="left", expand=True)
            
            # Badge de Estado
            f_st = ctk.CTkFrame(row, fg_color="transparent")
            f_st.pack(side="left", expand=True)
            ctk.CTkLabel(f_st, text=icon, font=("Arial", 14)).pack(side="left", padx=5)
            ctk.CTkLabel(f_st, text=estado.upper(), text_color=color_st, font=("Roboto", 11, "bold")).pack(side="left")

    def limpiar_datos(self):
        # Borrar filas y mostrar empty state
        for widget in self.scroll_tabla.winfo_children():
            if widget != self.empty_state: widget.destroy()
        self.empty_state.pack(fill="both", expand=True, pady=80)

    def crear_botones_demo(self):
        # Botones flotantes solo para probar la UI
        fab = ctk.CTkFrame(self, fg_color="transparent")
        fab.place(relx=0.95, rely=0.95, anchor="se")
        ctk.CTkButton(fab, text="Simular Datos", command=self.mostrar_datos_demo, fg_color="green").pack(pady=5)
        ctk.CTkButton(fab, text="Limpiar", command=self.limpiar_datos, fg_color="gray").pack(pady=5)

if __name__ == "__main__":
    app = DashboardAsistenciaPro()
    app.mainloop()