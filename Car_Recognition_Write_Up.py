# Imports needed for handling configuration of user screens in tkinter
import tkinter as tk
import Main_menu_write_up
import Main_application_window_write_up


class RecognitionApplication(tk.Tk):
    # setting a dictionary of frames, tkinter loops through this to find the correct one
    frames = {}

    def __init__(self, *args, **kwargs):
        tk.Tk.__init__(self, *args, **kwargs)
        # sets the main tk.Frame object for all windows
        container = tk.Frame(self, height=1200, width=800)
        container.pack(side="top", fill="both", expand=True)

        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        for F in (Main_menu_write_up.MainMenu, Main_application_window_write_up.MainApplicationWindow):
            # instantiation of all windows
            # Main_application_window.MainApplicationWindow
            # print("Instantiating", F)
            self.frame = F(parent=container, controller=self)
            self.frames[F] = self.frame
            self.frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(Main_menu_write_up.MainMenu)

    # function is called whenever a new frame needs to be shown
    def show_frame(self, cont):
        frame = self.frames[cont]
        frame.tkraise()


if __name__ == "__main__":
    mainObj = RecognitionApplication()
    mainObj.geometry('1200x800')
    mainObj.title('Car recognition application')
    mainObj.mainloop()
