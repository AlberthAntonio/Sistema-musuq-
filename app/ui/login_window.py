import customtkinter as ctk
from app.controllers.auth_controller import AuthController

class LoginWindow(ctk.CTkFrame):
    def __init__(self, master, on_login_success):
        super().__init__(master)
        self.on_login_success = on_login_success
        self.controller = AuthController()

        # Centramos el login visualmente
        self.place(relx=0.5, rely=0.5, anchor="center")

        # --- Diseño del Login ---
        self.configure(fg_color="transparent") # Fondo transparente para el frame contenedor

        # Card o Tarjeta de Login
        self.card = ctk.CTkFrame(self, width=400, height=450, corner_radius=20)
        self.card.pack(padx=20, pady=20)

        # Título
        ctk.CTkLabel(self.card, text="Iniciar Sesión", font=("Roboto", 24, "bold")).pack(pady=(40, 20))

        # Inputs
        self.entry_user = ctk.CTkEntry(self.card, width=250, placeholder_text="Usuario")
        self.entry_user.pack(pady=10)
        self.entry_user.bind("<Return>", self.intentar_login)

        self.entry_pass = ctk.CTkEntry(self.card, width=250, placeholder_text="Contraseña", show="*")
        self.entry_pass.pack(pady=10)
        self.entry_pass.bind("<Return>", self.intentar_login)

        # Botón
        self.btn_login = ctk.CTkButton(self.card, text="INGRESAR", width=250, command=self.intentar_login)
        self.btn_login.pack(pady=30)

        # Mensaje de error
        self.lbl_mensaje = ctk.CTkLabel(self.card, text="", text_color="#e74c3c", font=("Roboto", 12))
        self.lbl_mensaje.pack(pady=5)

    def intentar_login(self, event=None):
        """
        Se ejecuta al dar clic (event=None) o al presionar Enter (event=<objeto evento>)
        """
        usuario = self.entry_user.get()
        password = self.entry_pass.get()

        exito, mensaje, user_obj = self.controller.login(usuario, password)

        if exito:
            self.lbl_mensaje.configure(text="¡Éxito!", text_color="#2ecc71")
            # Retraso pequeño para que se vea el mensaje de éxito
            self.after(500, lambda: self.on_login_success(user_obj))
        else:
            self.lbl_mensaje.configure(text=mensaje, text_color="#e74c3c")