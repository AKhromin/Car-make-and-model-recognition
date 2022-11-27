import tkinter as tk

root = tk.Tk()
root.title("Game")

frame = tk.Frame(root)
frame.pack()

canvas = tk.Canvas(frame, bg="purple", width=700, height=400)
canvas.pack()

background = tk.PhotoImage(file='DESIGN IMAGES/MAIN MENU/5. Start.png')
canvas.create_image(350, 200, image=background)

root.mainloop()
