import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk

class Recognition_application(tk.Tk):
    def __init__(self, *args, **kwargs):
        tk.Tk.__init__(self, *args, **kwargs)

        container = tk.Frame(self, height=1200, width=800)
        container.pack(side="top", fill="both", expand=True)

        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        for F in (Main_menu, Main_application_window, SettingsPage): #Title, Buttons):
            self.frame = F(parent=container, controller=self)

            self.frames[F] = self.frame
            self.frame.grid(row=0, column=0, sticky="nsew")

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

        bg_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/3. Main menu background.png')
        bg_img_lbl = tk.Label(self, image=bg_img)
        bg_img_lbl.image = bg_img
        bg_img_lbl.place(x=0, y=0)

        start_btn_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/5. Start (400 × 135px).png')
        start_lbl = tk.Label()
        start_lbl.image = start_btn_img
        start_lbl.pack()
        start_btn = tk.Button(self, image=start_btn_img, command=lambda: controller.show_frame(Main_application_window))
        start_btn.place(x=750, y=50)

        processed_btn_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/6. Processed images (400 × 135px).png')
        processed_img_lbl = tk.Label()
        processed_img_lbl.image = processed_btn_img
        processed_img_lbl.pack()
        processed_btn = tk.Button(self, image=processed_btn_img, command=lambda: print('processed images button click'))
        processed_btn.place(x=750, y=250)

        settings_btn_image = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/7. Settings (400 × 135px).png')
        settings_img_lbl = tk.Label()
        settings_img_lbl.image = settings_btn_image
        settings_img_lbl.pack()
        settings_img_btn = tk.Button(self, image=settings_btn_image, command=lambda: controller.show_frame(SettingsPage))
        settings_img_btn.place(x=750, y=450)

        title_image = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/4. Title 1.png')
        title_image_lbl = tk.Label(self)
        title_image_lbl.image = title_image
        title_image_lbl.place(x=10, y=10)


# class Title(tk.Frame):
#     def __init__(self, parent, controller):
#         tk.Frame.__init__(self, parent)
#         self.Title = tk.Label(self, text="Title")
#         self.Title.place(x=15, y=10)
#
#         TitleImage = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/4. Title.png')
#         TitleLabel = tk.Label(image=TitleImage)
#         TitleLabel.pack()
#
# class Buttons(tk.Frame):
#     def __init__(self, parent, controller):
#         tk.Frame.__init__(self, parent)
#         self.Buttons = tk.Label(self, text="Buttons")
#         self.Buttons.place(x=15, y=10)
#
#         start_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/5. Start (400 × 135px).png')
#         start_btn = tk.Button(self, image=start_img, command=lambda: controller.show_frame(Main_application_window))
#         start_btn.pack(side='bottom', fill=tk.X)
#
class SettingsPage(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        label = tk.Label(self, text="Settings Page")
        label.pack(padx=10, pady=10)

        switch_window_button = tk.Button(self, text="Go to the Main application window screen",
                                         command=lambda: controller.show_frame(Main_application_window))
        switch_window_button.pack(side="bottom", fill=tk.X)
#
#
class Main_application_window(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        label = tk.Label(self, text="Main Application Window!")
        label.pack(padx=10, pady=10)
        switch_window_button = ttk.Button(self, text="Return to menu",
                                          command=lambda: controller.show_frame(Main_menu))
        switch_window_button.pack(side="bottom", fill=tk.X)


if __name__ == "__main__":
    testObj = Recognition_application()
    testObj.mainloop()
