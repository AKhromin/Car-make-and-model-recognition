import sys
import tkinter as tk
import json
from tkinter import ttk
import Main_application_window
import Settings_menu
import Main_menu

with open('resources.json') as file:
    data = json.load(file)


class RecognitionApplication(tk.Tk):
    frames = {}
    def __init__(self, *args, **kwargs):
        tk.Tk.__init__(self, *args, **kwargs)
        container = tk.Frame(self, height=1200, width=800)
        container.pack(side="top", fill="both", expand=True)

        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        # self.frames = {}
        for F in (Main_menu.MainMenu, Main_application_window.MainApplicationWindow):
            # print("Instantiating", F)
            # instantiation of all windows
            self.frame = F(parent=container, controller=self)
            self.frames[F] = self.frame
            self.frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(Main_menu.MainMenu)

    def show_frame(self, cont):
        frame = self.frames[cont]
        frame.tkraise()


if __name__ == "__main__":
    testObj = RecognitionApplication()
    testObj.geometry('1200x800')
    testObj.title('Car recognition application')
    testObj.mainloop()
