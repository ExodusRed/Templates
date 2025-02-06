import tkinter as tk

class MenuView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.create_widgets()

    def create_widgets(self):
        tk.Label(self, text="Main Menu", font=("Arial", 16)).pack(pady=20)

        def go_to_settings():
            from views.settings_view import SettingsView  # ✅ Import inside function
            self.controller.show_frame(SettingsView)

        tk.Button(self, text="Go to Settings", command=go_to_settings).pack(pady=10)
