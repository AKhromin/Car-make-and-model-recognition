# Imports needed for handling configuration of user screens in tkinter and json files
import tkinter as tk


class MainMenu(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        # background frame where all other button frames and image frames are placed in
        bg_frame = tk.Frame(self, width=1200, height=800)
        bg_frame.pack()

        # placing of the background image in the background frame
        bg_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/3. Main menu background.png')
        bg_img_lbl = tk.Label(bg_frame, image=bg_img)
        bg_img_lbl.image = bg_img
        bg_img_lbl.pack()


