import tkinter as tk
import math

# Ventana
ventana = tk.Tk()
ventana.title("Corazón Animado")
ventana.geometry("600x600")
ventana.configure(bg="black")

# Canvas
canvas = tk.Canvas(ventana, width=600, height=600, bg="black", highlightthickness=0)
canvas.pack()

nombre = "Mayleen"

# Lista para guardar partículas
particulas = []

# Crear puntos del corazón
for t in range(0, 360, 2):
    rad = math.radians(t)

    x = 16 * math.sin(rad) ** 3
    y = -(13 * math.cos(rad)
          - 5 * math.cos(2 * rad)
          - 2 * math.cos(3 * rad)
          - math.cos(4 * rad))

    # Escalar y mover al centro
    x = x * 15 + 300
    y = y * 15 + 300

    punto = canvas.create_oval(x, y, x + 4, y + 4,
                               fill="red", outline="red")

    particulas.append((punto, x, y))

# Texto del centro
texto = canvas.create_text(
    300, 300,
    text=nombre,
    fill="white",
    font=("Arial", 28, "bold")
)

# Animación
escala = 1
direccion = 0.02

def animar():
    global escala, direccion

    escala += direccion

    if escala > 1.15 or escala < 0.9:
        direccion *= -1

    for punto, x, y in particulas:
        nx = (x - 300) * escala + 300
        ny = (y - 300) * escala + 300

        canvas.coords(punto, nx, ny, nx + 4, ny + 4)

    ventana.after(30, animar)

animar()

ventana.mainloop()