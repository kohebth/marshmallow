import pcbnew
import tkinter as tk
import threading
from pcbnew import ActionPlugin

class SliderPlugin(ActionPlugin):
    def __init__(self):
        super().__init__()
        self.name = "Tkinter Slider Plugin"
        self.category = "Custom Tools"
        self.description = "A plugin that shows a Tkinter slider."

    def show_ui(self):
        root = tk.Tk()
        root.title("Parameter Slider")
        root.geometry("300x150")

        label = tk.Label(root, text="Value: 50")
        label.pack(pady=10)

        def update_value(val):
            label.config(text=f"Value: {val}")
            print(f"Slider value: {val}")

        slider = tk.Scale(root, from_=0, to=100, orient="horizontal", command=update_value)
        slider.pack(pady=10)

        root.mainloop()  # Keep UI responsive

    def Run(self):
        threading.Thread(target=self.show_ui, daemon=True).start()

SliderPlugin().register()
