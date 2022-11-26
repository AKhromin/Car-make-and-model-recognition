import tkinter as tk
from PIL import Image

root = tk.Tk()
root.title("Game")

frame = tk.Frame(root)
frame.pack()

canvas = tk.Canvas(frame, bg="black", width=700, height=400)
canvas.pack()

background = tk.PhotoImage(file='/DESIGN IMAGES/MAIN MENU/5. Start.png')
canvas.create_image(350, 200, image=background)

character = tk.PhotoImage(file="hero.png")
canvas.create_image(30, 30, image=character)

root.mainloop()
