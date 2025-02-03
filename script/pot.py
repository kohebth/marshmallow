import tkinter as tk
import subprocess

def update_pot(value):
    pos = float(value) / 100  # Convert slider value (0-100) to SPICE range (0-1)
    command = f"alter @A_MRES1[param]=pos\nrun\n"
    ngspice.stdin.write(command)
    ngspice.stdin.flush()

# Start GUI
root = tk.Tk()
root.title("Potentiometer Control")

slider = tk.Scale(root, from_=0, to=100, orient="horizontal", command=update_pot)
slider.pack()

root.mainloop()