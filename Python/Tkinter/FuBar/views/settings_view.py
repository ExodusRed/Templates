import tkinter as tk

class SettingsView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.create_widgets()

    def create_widgets(self):
        tk.Label(self, text="Settings", font=("Arial", 16)).pack(pady=20)

        def go_to_menu():
            from views.menu_view import MenuView  # ✅ Import inside function
            self.controller.show_frame(MenuView)

        tk.Button(self, text="Back to Menu", command=go_to_menu).pack(pady=10)
