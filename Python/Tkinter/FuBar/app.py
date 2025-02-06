import tkinter as tk
from views.menu_view import MenuView
from views.settings_view import SettingsView

class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Modular Tkinter App")
        self.geometry("500x400")

        # Container for all frames
        self.container = tk.Frame(self)
        self.container.pack(fill="both", expand=True)

        self.frames = {}

        # Register all views here
        for F in (MenuView, SettingsView):
            frame = F(self.container, self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(MenuView)

    def show_frame(self, frame_class):
        """Bring the requested frame to the front"""
        frame = self.frames[frame_class]
        frame.tkraise()
