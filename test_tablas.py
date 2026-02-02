import customtkinter as ctk
from tkinter import ttk
import tkinter as tk

# Configuración Global a Modo Oscuro
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class LaboratorioTablasDark(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Galería de 10 Modelos de Tablas Dark")
        self.geometry("1100x650")

        # Datos Dummy para popular las tablas
        self.datos = [
            ("U001", "Carlos Sánchez", "Desarrollador Senior", "Activo", "$4500"),
            ("U002", "Ana Roberts", "UX Designer", "Activo", "$3800"),
            ("U003", "Roberto Díaz", "Project Manager", "Pendiente", "$5200"),
            ("U004", "Lucía Méndez", "QA Lead", "Inactivo", "$3200"),
            ("U005", "Miguel Ángel", "DevOps Engineer", "Activo", "$4700"),
            ("U006", "Sofia Chen", "Data Analyst", "Activo", "$4100"),
            ("U007", "Javier Bardem", "Backend Dev", "Pendiente", "$3900"),
            ("U008", "Elena Nito", "HR Specialist", "Activo", "$2500"),
            ("U009", "Pedro Pascal", "Security Lead", "Activo", "$5500"),
            ("U010", "Kim Wexler", "Legal Advisor", "Inactivo", "$6000"),
             ("U011", "Saul G.", "Marketing", "Activo", "$3000"),
        ]
        self.headers_gen = ["ID", "NOMBRE", "ROL", "ESTADO", "SALARIO"]

        # Contenedor Principal de Pestañas
        self.tabview = ctk.CTkTabview(self)
        self.tabview.pack(fill="both", expand=True, padx=10, pady=10)

        # --- Definición de las 10 Pestañas ---
        tabs_names = [
            "1. Treeview Clásico Dark",
            "2. Treeview Zebra (Rayado)",
            "3. Cards Modernas (Acciones)",
            "4. Cards Minimalistas",
            "5. Cards con 'Badges'",
            "6. Grid Limpio (SaaS)",
            "7. Grid con Bordes (Excel)",
            "8. Lista Simple Seleccionable",
            "9. Cards Interactivas (Hover)",
            "10. Grid Denso (Compacto)"
        ]

        for t in tabs_names:
            self.tabview.add(t)

        # --- Inicialización de Modelos ---
        # Treeviews (Requieren estilos globales)
        self.setup_treeview_style()
        self.model_1_treeview_classic(self.tabview.tab(tabs_names[0]))
        self.model_2_treeview_zebra(self.tabview.tab(tabs_names[1]))
        
        # CustomTkinter puro (Cards y Grids)
        self.model_3_cards_actions(self.tabview.tab(tabs_names[2]))
        self.model_4_cards_minimal(self.tabview.tab(tabs_names[3]))
        self.model_5_cards_badges(self.tabview.tab(tabs_names[4]))
        self.model_6_grid_clean(self.tabview.tab(tabs_names[5]))
        self.model_7_grid_bordered(self.tabview.tab(tabs_names[6]))
        self.model_8_simple_listbox(self.tabview.tab(tabs_names[7]))
        self.model_9_cards_hover(self.tabview.tab(tabs_names[8]))
        self.model_10_grid_dense(self.tabview.tab(tabs_names[9]))

    # ===================================================================
    # SECCIÓN TREEVIEW (Modelos 1 y 2)
    # ===================================================================
    def setup_treeview_style(self):
        # Configuración global del estilo TTK para que coincida con el Dark Mode
        style = ttk.Style()
        style.theme_use("clam")

        # Colores base
        bg_dark = "#2b2b2b"
        bg_darker = "#1a1a1a"
        text_light = "#e0e0e0"
        header_bg = "#34495e"
        selected_bg = "#2980b9"

        # Estilo General
        style.configure("Dark.Treeview",
                        background=bg_dark,
                        foreground=text_light,
                        fieldbackground=bg_dark,
                        borderwidth=0,
                        font=("Roboto", 10))
        
        # Estilo de Cabecera
        style.configure("Dark.Treeview.Heading",
                        background=header_bg,
                        foreground="white",
                        relief="flat",
                        font=("Roboto", 11, "bold"),
                        padding=5)
        
        # Color de selección
        style.map("Dark.Treeview",
                  background=[('selected', selected_bg)],
                  foreground=[('selected', 'white')])

    def _create_base_treeview(self, parent, style_name="Dark.Treeview"):
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=5, pady=5)
        
        columns = ("id", "nom", "rol", "st", "sal")
        tree = ttk.Treeview(frame, columns=columns, show="headings", style=style_name)
        
        headers = ["ID U.", "Nombre Completo", "Rol/Cargo", "Status", "Salario/Mes"]
        widths = [60, 180, 150, 100, 100]
        
        for i, col in enumerate(columns):
            tree.heading(col, text=headers[i])
            tree.column(col, width=widths[i], anchor="w" if i > 0 else "center")

        scrollbar = ctk.CTkScrollbar(frame, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        tree.pack(fill="both", expand=True)
        return tree

    # MODELO 1: El Estándar Robusto
    def model_1_treeview_classic(self, parent):
        tree = self._create_base_treeview(parent)
        for data in self.datos:
            tree.insert("", "end", values=data)

    # MODELO 2: Rayado para facilitar lectura
    def model_2_treeview_zebra(self, parent):
        tree = self._create_base_treeview(parent)
        # Definimos etiquetas para filas pares/impares
        tree.tag_configure("odd", background="#2b2b2b")
        tree.tag_configure("even", background="#363636") # Un poco más claro

        for i, data in enumerate(self.datos):
            tag = "even" if i % 2 == 0 else "odd"
            tree.insert("", "end", values=data, tags=(tag,))

    # ===================================================================
    # SECCIÓN CARDS / TARJETAS (Modelos 3, 4, 5, 9)
    # ===================================================================
    
    # Helper para crear el contenedor scrolleable y la cabecera falsa
    def _setup_scrollable_container(self, parent, header_texts):
        header_frame = ctk.CTkFrame(parent, height=40, fg_color="#34495e")
        header_frame.pack(fill="x", padx=5, pady=(5,0))
        for h in header_texts:
            ctk.CTkLabel(header_frame, text=h, font=("Roboto",11,"bold"), text_color="white").pack(side="left", expand=True)
            
        scroll = ctk.CTkScrollableFrame(parent, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=5, pady=5)
        return scroll

    # MODELO 3: El más útil para apps de gestión
    def model_3_cards_actions(self, parent):
        scroll = self._setup_scrollable_container(parent, ["ID", "USUARIO", "ROL", "ACCIONES"])
        
        for data in self.datos:
            card = ctk.CTkFrame(scroll, fg_color="gray20", corner_radius=6)
            card.pack(fill="x", pady=3)
            
            ctk.CTkLabel(card, text=data[0], width=60, font=("Roboto Mono", 11)).pack(side="left", padx=10)
            ctk.CTkLabel(card, text=data[1], font=("Roboto", 12, "bold")).pack(side="left", expand=True, anchor="w")
            ctk.CTkLabel(card, text=data[2], text_color="gray").pack(side="left", padx=20, expand=True)

            # Botones de acción
            btn_box = ctk.CTkFrame(card, fg_color="transparent")
            btn_box.pack(side="right", padx=10)
            ctk.CTkButton(btn_box, text="✏️", width=30, fg_color="#f39c12", hover_color="#d35400").pack(side="left", padx=2)
            ctk.CTkButton(btn_box, text="🗑️", width=30, fg_color="#c0392b", hover_color="#e74c3c").pack(side="left", padx=2)

    # MODELO 4: Simple, sin bordes, muy limpio
    def model_4_cards_minimal(self, parent):
        scroll = self._setup_scrollable_container(parent, self.headers_gen)
        for data in self.datos:
            # fg_color="transparent" hace que no parezca una tarjeta, sino una fila limpia
            row = ctk.CTkFrame(scroll, fg_color="transparent")
            row.pack(fill="x", pady=4)
            # Separador inferior sutil
            border = ctk.CTkFrame(scroll, height=1, fg_color="gray30")
            border.pack(fill="x")

            for i, item in enumerate(data):
                font = ("Roboto", 11, "bold") if i == 1 else ("Roboto", 11)
                color = "white" if i == 1 else "gray"
                ctk.CTkLabel(row, text=item, font=font, text_color=color).pack(side="left", expand=True)

    # MODELO 5: Uso de "Badges" de color para estados
    def model_5_cards_badges(self, parent):
        scroll = self._setup_scrollable_container(parent, ["ID", "NOMBRE", "STATUS VISUAL", "SALARIO"])
        for data in self.datos:
            card = ctk.CTkFrame(scroll, fg_color="gray18", corner_radius=8)
            card.pack(fill="x", pady=4, padx=2)
            
            ctk.CTkLabel(card, text=data[0], width=60).pack(side="left", padx=10)
            ctk.CTkLabel(card, text=data[1], width=150, anchor="w").pack(side="left")
            
            # BADGE LÓGICA
            status = data[3]
            bg_color = "#27ae60" if status == "Activo" else ("#c0392b" if status == "Inactivo" else "#f39c12")
            badge = ctk.CTkLabel(card, text=status.upper(), fg_color=bg_color, text_color="white", font=("Roboto", 9, "bold"), corner_radius=4, width=70)
            badge.pack(side="left", expand=True)

            ctk.CTkLabel(card, text=data[4], font=("Roboto Mono", 11)).pack(side="right", padx=20)

    # MODELO 9: Tarjetas que reaccionan al pasar el mouse
    def model_9_cards_hover(self, parent):
        scroll = ctk.CTkScrollableFrame(parent)
        scroll.pack(fill="both", expand=True, padx=5, pady=5)
        
        ctk.CTkLabel(scroll, text="💡 Pasa el mouse sobre las filas", font=("Roboto", 12, "italic")).pack(pady=10)

        default_color = "gray20"
        hover_color = "#34495e"

        def on_enter(e, frame): frame.configure(fg_color=hover_color)
        def on_leave(e, frame): frame.configure(fg_color=default_color)

        for data in self.datos:
            card = ctk.CTkFrame(scroll, fg_color=default_color, corner_radius=6, height=50)
            card.pack(fill="x", pady=3)
            
            # Eventos de Hover
            card.bind("<Enter>", lambda e, f=card: on_enter(e, f))
            card.bind("<Leave>", lambda e, f=card: on_leave(e, f))
            
            # Para que el hover funcione, los labels internos deben ser "transparentes" a los eventos mouse
            # (Truco: no unbind, sino que el frame contenedor maneje el color)
            ctk.CTkLabel(card, text=data[1], font=("Roboto", 13, "bold")).pack(side="left", padx=20)
            ctk.CTkLabel(card, text=data[2], text_color="gray").pack(side="left")
            ctk.CTkLabel(card, text="➡️", text_color="gray").pack(side="right", padx=20)


    # ===================================================================
    # SECCIÓN GRID (Modelos 6, 7, 10)
    # ===================================================================
    def _setup_grid_base(self, parent, columns_weights):
        scroll = ctk.CTkScrollableFrame(parent, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=5, pady=5)
        for i, weight in enumerate(columns_weights):
            scroll.columnconfigure(i, weight=weight)
        return scroll

    # MODELO 6: Estilo SaaS moderno, sin líneas verticales
    def model_6_grid_clean(self, parent):
        scroll = self._setup_grid_base(parent, [1, 3, 2, 2, 1])
        
        # Cabeceras
        for i, h in enumerate(self.headers_gen):
            ctk.CTkLabel(scroll, text=h.upper(), font=("Roboto", 10, "bold"), text_color="gray70").grid(row=0, column=i, sticky="w", pady=10, padx=5)
            
        # Datos
        for r_idx, data in enumerate(self.datos):
            row = r_idx + 1
            for c_idx, item in enumerate(data):
                color = "white" if c_idx == 1 else "gray80"
                font = ("Roboto", 11, "bold") if c_idx == 1 else ("Roboto", 11)
                ctk.CTkLabel(scroll, text=item, text_color=color, font=font, anchor="w").grid(row=row, column=c_idx, sticky="ew", pady=5, padx=5)
            
            # Separador muy sutil
            ctk.CTkFrame(scroll, height=1, fg_color="gray25").grid(row=row+1, column=0, columnspan=5, sticky="ew")

    # MODELO 7: Simulando una hoja de cálculo con bordes
    def model_7_grid_bordered(self, parent):
        scroll = ctk.CTkScrollableFrame(parent, fg_color="gray15") # Fondo ligeramente distinto
        scroll.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Configuración de pesos
        for i in range(5): scroll.columnconfigure(i, weight=1)

        for r_idx, row_data in enumerate([self.headers_gen] + self.datos):
            is_header = r_idx == 0
            bg = "#2c3e50" if is_header else ("gray20" if r_idx % 2 == 0 else "gray25")
            fg = "white" if is_header else "gray90"
            font = ("Roboto", 11, "bold") if is_header else ("Roboto", 10)

            for c_idx, item in enumerate(row_data):
                # El truco de los bordes en grid: un frame contenedor con padding
                cell_frame = ctk.CTkFrame(scroll, fg_color="gray40", corner_radius=0) # Color del borde
                cell_frame.grid(row=r_idx, column=c_idx, sticky="nsew", padx=1, pady=1) # Grosor del borde
                
                content = ctk.CTkLabel(cell_frame, text=item, fg_color=bg, text_color=fg, font=font, corner_radius=0)
                content.pack(fill="both", expand=True, padx=1, pady=1) # Margen interno

    # MODELO 10: Alta densidad de información (letra pequeña, poco espacio)
    def model_10_grid_dense(self, parent):
        scroll = self._setup_grid_base(parent, [1, 2, 2, 1, 1])
        scroll.configure(fg_color="gray10") # Fondo más oscuro

        # Cabeceras compactas
        for i, h in enumerate(self.headers_gen):
            ctk.CTkLabel(scroll, text=h, font=("Arial", 9, "bold"), text_color="gray60").grid(row=0, column=i, sticky="w", pady=5, padx=2)
        ctk.CTkFrame(scroll, height=1, fg_color="gray50").grid(row=1, column=0, columnspan=5, sticky="ew")

        # Datos compactos
        for r_idx, data in enumerate(self.datos):
            row = r_idx + 2
            for c_idx, item in enumerate(data):
                # Fuente monospace para números ayuda en densidad
                font = ("Roboto Mono", 10) if c_idx in [0, 4] else ("Arial", 10)
                ctk.CTkLabel(scroll, text=item, font=font, anchor="w").grid(row=row, column=c_idx, sticky="ew", pady=1, padx=2)

    # ===================================================================
    # OTRAS (Modelo 8)
    # ===================================================================
    # MODELO 8: Lista simple (no es una tabla real, pero se usa como tal)
    def model_8_simple_listbox(self, parent):
        fr = ctk.CTkFrame(parent, fg_color="transparent")
        fr.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(fr, text="Vista simplificada (Solo nombres)", font=("Roboto", 14)).pack(pady=(0,10))

        # Usamos el Listbox de Tkinter clásico pero estilizado
        listbox = tk.Listbox(fr, bg="#2b2b2b", fg="white", 
                             selectbackground="#3498db", selectforeground="white",
                             font=("Roboto", 12), bd=0, highlightthickness=1, highlightbackground="gray30", relief="flat")
        listbox.pack(fill="both", expand=True, side="left")
        
        scrollbar = ctk.CTkScrollbar(fr, command=listbox.yview)
        scrollbar.pack(fill="y", side="right")
        listbox.config(yscrollcommand=scrollbar.set)

        for data in self.datos:
            # Formateamos el texto para que parezca tener columnas
            texto_formateado = f"{data[0]} | {data[1]}  ({data[2]})"
            listbox.insert("end", texto_formateado)

if __name__ == "__main__":
    app = LaboratorioTablasDark()
    app.mainloop()