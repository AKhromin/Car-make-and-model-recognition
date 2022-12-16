import sys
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
        for F in (Main_menu, Main_application_window):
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
        # MainMainWindow = tk.Toplevel(master=parent)
        # MainMainWindow.title('Main Meny')
        # MainMainWindow.geometry('1200x800')

        def ShowSettingsWindow():
            SettingsWindow = tk.Toplevel(master=parent)
            SettingsWindow.title('Settings')
            SettingsWindow.geometry('1200x800')

            bg_img = tk.PhotoImage(file='DESIGN IMAGES/MAIN MENU/3. Main menu background.png')
            bg_img_lbl = tk.Label(SettingsWindow, image=bg_img)
            bg_img_lbl.image = bg_img
            bg_img_lbl.place(x=0, y=0)

            back_btn_image = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/5. Start (400 × 135px).png')
            back_img_lbl = tk.Label()
            back_img_lbl.image = back_btn_image
            back_img_lbl.pack()
            back_img_btn = tk.Button(SettingsWindow, image=back_btn_image, borderwidth=0, command=lambda: controller.show_frame(Main_menu))
            back_img_btn.place(x=30, y=30)

        bg_frame = tk.Frame(self, width=1200, height=800)
        bg_frame.pack()

        bg_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/3. Main menu background.png')
        bg_img_lbl = tk.Label(bg_frame, image=bg_img)
        bg_img_lbl.image = bg_img
        bg_img_lbl.pack()

        start_btn_frame = tk.Frame(bg_frame)
        start_btn_frame.place(x=750, y=30)

        start_btn_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/5. Start (400 × 135px).png')
        start_lbl = tk.Label()
        start_lbl.image = start_btn_img
        start_lbl.pack()
        start_btn = tk.Button(start_btn_frame, image=start_btn_img, borderwidth=0, command=lambda: controller.show_frame(Main_application_window))
        start_btn.pack()

        processed_btn_img_frame = tk.Frame(bg_frame)
        processed_btn_img_frame.place(x=750, y=200)

        processed_btn_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/6. Processed images (400 × 135px).png')
        processed_img_lbl = tk.Label()
        processed_img_lbl.image = processed_btn_img
        processed_img_lbl.pack()
        processed_btn = tk.Button(processed_btn_img_frame, image=processed_btn_img, borderwidth=0, command=lambda: print('processed images button click'))
        processed_btn.pack()

        settings_btn_img_frame = tk.Frame(bg_frame)
        settings_btn_img_frame.place(x=750, y=370)

        settings_btn_image = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/7. Settings (400 × 135px).png')
        settings_img_lbl = tk.Label()
        settings_img_lbl.image = settings_btn_image
        settings_img_lbl.pack()
        settings_img_btn = tk.Button(settings_btn_img_frame, image=settings_btn_image, borderwidth=0, command=ShowSettingsWindow)
        settings_img_btn.pack()

        exit_btn_img_frame = tk.Frame(bg_frame)
        exit_btn_img_frame.place(x=750, y=540)

        exit_btn_image = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/8. Exit (400 x 135px).png')
        exit_btn_image_lbl = tk.Label()
        exit_btn_image_lbl.image = exit_btn_image
        exit_btn_image_lbl.pack()
        exit_btn = tk.Button(exit_btn_img_frame, image=exit_btn_image, borderwidth=0, command=lambda: sys.exit())
        exit_btn.pack()

        title_img_frame = tk.Frame(bg_frame)
        title_img_frame.place(x=50, y=30)

        title_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/4. Title (600 × 200px).png')
        title_img_lbl = tk.Label(title_img_frame, highlightthickness=0, borderwidth=0, image=title_img)
        title_img_lbl.image = title_img
        title_img_lbl.pack()


class Main_application_window(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        def ShowSettingsWindow():
            SettingsWindow = tk.Toplevel(master=parent)
            SettingsWindow.title('Settings')
            SettingsWindow.geometry('1200x800')

            bg_img = tk.PhotoImage(file='DESIGN IMAGES/MAIN MENU/3. Main menu background.png')
            bg_img_lbl = tk.Label(SettingsWindow, image=bg_img)
            bg_img_lbl.image = bg_img
            bg_img_lbl.place(x=0, y=0)

        bg_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/3. Main menu background.png')
        bg_img_lbl = tk.Label(self, image=bg_img)
        bg_img_lbl.image = bg_img
        bg_img_lbl.place(x=0, y=0)

        back_btn_image = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN APPLICATION WINDOW/13. Back (135 × 50px).png')
        back_img_lbl = tk.Label()
        back_img_lbl.image = back_btn_image
        back_img_lbl.pack()
        back_img_btn = tk.Button(self, image=back_btn_image, borderwidth=0, command=lambda: controller.show_frame(Main_menu))
        back_img_btn.place(x=30, y=30)

        title_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN APPLICATION WINDOW/3. Title (800 × 52px).png')
        title_img_lbl = tk.Label(self, highlightthickness=0, borderwidth=0, image=title_img)
        title_img_lbl.image = title_img
        title_img_lbl.place(x=200, y=32)

        uploaded_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN APPLICATION WINDOW/4. Uploaded image (640 × 420px).png')
        uploaded_img_lbl = tk.Label(self, highlightthickness=0, borderwidth=0, image=uploaded_img)
        uploaded_img_lbl.image = uploaded_img
        uploaded_img_lbl.place(x=75, y=90)

        upload_btn_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN APPLICATION WINDOW/7. Upload image (300 × 90px).png')
        upload_btn_lbl = tk.Label()
        upload_btn_lbl.image = upload_btn_img
        upload_btn_lbl.pack()
        upload_btn = tk.Button(self, image=upload_btn_img, borderwidth=0)
        upload_btn.place(x=75, y=520)

        start_rec_btn_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN APPLICATION WINDOW/8. Start Recognition (300 × 90px).png')
        start_rec_btn_lbl = tk.Label()
        start_rec_btn_lbl.image = start_rec_btn_img
        start_rec_btn_lbl.pack()
        start_rec_btn = tk.Button(self, image=start_rec_btn_img, borderwidth=0)
        start_rec_btn.place(x=410, y=520)

        output_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN APPLICATION WINDOW/5. Output (300 × 90px).png')
        output_img_lbl = tk.Label(self, highlightthickness=0, borderwidth=0, image=output_img)
        output_img_lbl.image = output_img
        output_img_lbl.place(x=850, y=100)

        percentage_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN APPLICATION WINDOW/6. Percentage output (300 × 300px).png')
        percentage_img_lbl = tk.Label(self, highlightthickness=0, borderwidth=0, image=percentage_img)
        percentage_img_lbl.image = percentage_img
        percentage_img_lbl.place(x=850, y=210)

        instructions_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN APPLICATION WINDOW/10. Instructions (640 x 100px).png')
        instructions_img_lbl = tk.Label(self, highlightthickness=0, borderwidth=0, image=instructions_img)
        instructions_img_lbl.image = instructions_img
        instructions_img_lbl.place(x=75, y=625)

        save_btn_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN APPLICATION WINDOW/11. Save image (300 × 90px).png')
        save_btn_img_lbl = tk.Label()
        save_btn_img_lbl.image = save_btn_img
        save_btn_img_lbl.pack()
        save_btn = tk.Button(self, image=save_btn_img, borderwidth=0)
        save_btn.place(x=849, y=520)

        settings_btn_image = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN APPLICATION WINDOW/12. Settings (300 × 90px).png')
        settings_img_lbl = tk.Label()
        settings_img_lbl.image = settings_btn_image
        settings_img_lbl.pack()
        settings_img_btn = tk.Button(self, image=settings_btn_image, borderwidth=0, command=ShowSettingsWindow)
        settings_img_btn.place(x=849, y=625)


if __name__ == "__main__":
    testObj = Recognition_application()
    testObj.geometry('1200x800')
    testObj.title('Car recognition application')
    #testObj.minsize(1200, 800)
    #testObj.maxsize(1200, 800)
    # testObj.attributes('-fullscreen', True)
    testObj.mainloop()
