import tkinter as tk
from tkinter import ttk
# from PIL import Image, ImageTk

class Recognition_application(tk.Tk):
    def __init__(self, *args, **kwargs):
        tk.Tk.__init__(self, *args, **kwargs)
        self.wm_title("Car make and model recognition")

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

        # click_btn = PhotoImage(file='clickme.png')
        # img_label = Label(image=click_btn)
        # button = Button(win, image=click_btn, command=my_command,borderwidth=0)
        # button.pack(pady=30)

        # start_btn_img = tk.PhotoImage(file='DESIGN IMAGES/MAIN MENU/5. Start.png')
        # image = Image.open('DESIGN IMAGES/MAIN MENU/3. Main menu background.png')
        # img = image.resize((1600, 800))
        # start_btn_img = ImageTk.PhotoImage(img)

        # start_btn_img = tk.PhotoImage(file='DESIGN IMAGES/MAIN MENU/5. Start.png')
        # label1 = tk.Label()
        # label1.image = start_btn_img
        # label1.pack()
        # label1.bind('<Button-1>', lambda: controller.show_frame(Main_application_window))
        # start_btn = tk.Button(self, image=start_btn_img, command=lambda: controller.show_frame(Main_application_window))
        # start_btn.pack(side='bottom', fill=tk.X)
        #
        # title_img = tk.PhotoImage(file='DESIGN IMAGES/MAIN MENU/4. Title.png')
        # title_label = tk.Label()
        # title_label.image = title_img
        # title_label.pack()


class SettingsPage(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        label = tk.Label(self, text="Settings Page")
        label.pack(padx=10, pady=10)

        switch_window_button = tk.Button(self,text="Go to the Main application window screen",command=lambda: controller.show_frame(Main_application_window))
        switch_window_button.pack(side="bottom", fill=tk.X)


class Main_application_window(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        label = tk.Label(self, text="Main Application Window!")
        label.pack(padx=10, pady=10)
        switch_window_button = ttk.Button(self, text="Return to menu", command=lambda: controller.show_frame(Main_menu))
        switch_window_button.pack(side="bottom", fill=tk.X)


if __name__ == "__main__":
    testObj = Recognition_application()
    testObj.mainloop()


# def place_background(self):
    #     self.img = ImageTk.PhotoImage(file='DESIGN IMAGES/MAIN MENU/3. Main menu background.png')
    #     frame1 = tk.Frame(tk.Tk(), width=1200, height=800, bg=str(self.img))
    #     frame1.pack()
    #
    #     label = tk.Label(frame1, image=self.img)
    #     label.pack()
    #
    # def start_button(self):
    #     tk.Frame.__init__(self)
    #     photo = tk.PhotoImage(file='DESIGN IMAGES/MAIN MENU/5. Start.png')
    #
    #     tk.Button(image=photo).place(x=50, y=50)
    #     label = tk.Label(self, text='Start')
    #     label.pack(padx=50, pady=50)
