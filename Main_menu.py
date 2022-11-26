import tkinter as tk
from tkinter import ttk
# from PIL import Image, ImageTk

class Recognition_application(tk.Tk):
    def __init__(self, *args, **kwargs):
        tk.Tk.__init__(self, *args, **kwargs)

        container = tk.Frame(self, height=1200, width=800)
        container.pack(side="top", fill="both", expand=True)

        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        for F in (Main_menu, SettingsPage, Main_application_window):
            frame = F(container, self)

            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(Main_menu)

    def show_frame(self, Main_menu):
        frame = self.frames[Main_menu]
        frame.tkraise()


class Main_menu(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        label = tk.Label(self, text="Main Menu")
        label.pack(padx=10, pady=10)

        switch_window_button = tk.Button(self, text="Go to the Settings Page", command=lambda: controller.show_frame(SettingsPage))
        switch_window_button.pack(side="bottom", fill=tk.X)

        start_btn_img = tk.PhotoImage(file='DESIGN IMAGES/MAIN MENU/3. Main menu background.png')
        label1 = tk.Label()
        label1.image = start_btn_img
        label1.pack()
        label1.bind('<Button-1>', lambda: controller.show_frame(Main_application_window))
        start_btn = tk.Button(self, image=start_btn_img, command=lambda: controller.show_frame(Main_application_window))
        start_btn.pack(side='bottom', fill=tk.X)

class Title(tk.Frame):
    def __init__(self) -> None:
        super().__init__((200, 300), (1100, 25), "blue")
        self.Title = tk.Label(self, text="Title")
        self.Title.place(x=15, y=10)

class Buttons(tk.Frame):
    def __init__(self) -> None:
        super().__init__((200, 300), (1100, 25), "blue")
        self.Buttons = tk.Label(self, text="Buttons")
        self.Buttons.place(x=15, y=10)

class SettingsPage(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        label = tk.Label(self, text="Settings Page")
        label.pack(padx=10, pady=10)

        switch_window_button = tk.Button(self, text="Go to the Main application window screen",command=lambda: controller.show_frame(Main_application_window))
        switch_window_button.pack(side="bottom", fill=tk.X)


class Main_application_window(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        label = tk.Label(self, text="Main Application Window!")
        label.pack(padx=10, pady=10)
        switch_window_button = ttk.Button(self, text="Return to menu", command=lambda: controller.show_frame(Main_menu))
        switch_window_button.pack(side="bottom", fill=tk.X)


def create_UI():
    title = Title()
    buttons = Buttons()
    global UI_elements
    UI_elements = [title, buttons]


if __name__ == "__main__":
    window = tk.Tk()
    window.title('Car make and model recognition')
    window.geometry('1200x800')
    
    testObj = Recognition_application()
    testObj.mainloop()
