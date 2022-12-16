import sys
import tkinter as tk
from tkinter import ttk
# from PIL import Image, ImageTk


class RecognitionApplication(tk.Tk):
    def __init__(self, *args, **kwargs):
        tk.Tk.__init__(self, *args, **kwargs)
        container = tk.Frame(self, height=1200, width=800)
        container.pack(side="top", fill="both", expand=True)

        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        for F in (MainMenu, MainApplicationWindow):
            self.frame = F(parent=container, controller=self)

            self.frames[F] = self.frame
            self.frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(MainMenu)

    def show_frame(self, cont):
        frame = self.frames[cont]
        frame.tkraise()


class SettingsWindow():
    def __init__(self, parent=None, controller=None):
        SettingsWindow = tk.Toplevel(master=parent)
        SettingsWindow.title('Settings')
        SettingsWindow.geometry('1200x800')

        bg_img = tk.PhotoImage(file='DESIGN IMAGES/MAIN MENU/3. Main menu background.png')
        bg_img_lbl = tk.Label(SettingsWindow, image=bg_img)
        bg_img_lbl.image = bg_img
        bg_img_lbl.place(x=0, y=0)

        def _place_button(f_width, f_height, path, command):
            frame = tk.Frame(SettingsWindow)
            frame.place(x=f_width, y=f_height)

            img = tk.PhotoImage(master=parent, file=path)
            img_lbl = tk.Label()
            img_lbl.image = img
            img_lbl.pack()
            img_btn = tk.Button(frame, image=img, borderwidth=0, command=command)
            img_btn.pack()

        _place_button(30, 30, 'DESIGN IMAGES/MAIN MENU/5. Start (400 × 135px).png', command=lambda: print('start button clicked in settings'))


class MainMenu(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        def _show_settings_window():
            SettingsWindow()

        bg_frame = tk.Frame(self, width=1200, height=800)
        bg_frame.pack()

        bg_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/3. Main menu background.png')
        bg_img_lbl = tk.Label(bg_frame, image=bg_img)
        bg_img_lbl.image = bg_img
        bg_img_lbl.pack()

        def _place_button(parent_frame, f_width, f_height, path, command):
            frame = tk.Frame(parent_frame)
            frame.place(x=f_width, y=f_height)

            img = tk.PhotoImage(master=parent, file=path)
            img_lbl = tk.Label()
            img_lbl.image = img
            img_lbl.pack()
            img_btn = tk.Button(frame, image=img, borderwidth=0, command=command)
            img_btn.pack()

        def _place_image(parent_frame, f_width, f_height, path):
            frame = tk.Frame(parent_frame)
            frame.place(x=f_width, y=f_height)

            img = tk.PhotoImage(master=parent, file=path)
            img_lbl = tk.Label(frame, highlightthickness=0, borderwidth=0, image=img)
            img_lbl.image = img
            img_lbl.pack()

        _place_button(bg_frame, 750, 30, 'DESIGN IMAGES/MAIN MENU/5. Start (400 × 135px).png', command=lambda: controller.show_frame(MainApplicationWindow))
        _place_button(bg_frame, 750, 200, 'DESIGN IMAGES/MAIN MENU/6. Processed images (400 × 135px).png', command=lambda: print('processed images button click'))
        _place_button(bg_frame, 750, 370, 'DESIGN IMAGES/MAIN MENU/7. Settings (400 × 135px).png', command=_show_settings_window)
        _place_button(bg_frame, 750, 540, 'DESIGN IMAGES/MAIN MENU/8. Exit (400 x 135px).png', command=lambda: sys.exit())

        _place_image(bg_frame, 50, 30, 'DESIGN IMAGES/MAIN MENU/4. Title (600 × 200px).png')


class MainApplicationWindow(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        def _show_settings_window():
            SettingsWindow()

        bg_frame = tk.Frame(self, width=1200, height=800)
        bg_frame.pack()

        bg_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/3. Main menu background.png')
        bg_img_lbl = tk.Label(bg_frame, image=bg_img)
        bg_img_lbl.image = bg_img
        bg_img_lbl.place(x=0, y=0)

        def _place_button(parent_frame, f_width, f_height, path, command):
            frame = tk.Frame(parent_frame)
            frame.place(x=f_width, y=f_height)

            img = tk.PhotoImage(master=parent, file=path)
            img_lbl = tk.Label()
            img_lbl.image = img
            img_lbl.pack()
            img_btn = tk.Button(frame, image=img, borderwidth=0, command=command)
            img_btn.pack()

        def _place_image(parent_frame, f_width, f_height, path):
            frame = tk.Frame(parent_frame)
            frame.place(x=f_width, y=f_height)

            img = tk.PhotoImage(master=parent, file=path)
            img_lbl = tk.Label(frame, highlightthickness=0, borderwidth=0, image=img)
            img_lbl.image = img
            img_lbl.pack()

        _place_button(bg_frame, 30, 30, 'DESIGN IMAGES/MAIN APPLICATION WINDOW/13. Back (135 × 50px).png', command=lambda: controller.show_frame(MainMenu))
        _place_button(bg_frame, 75, 520, 'DESIGN IMAGES/MAIN APPLICATION WINDOW/7. Upload image (300 × 90px).png', command=lambda: print('upload image button clicked'))
        _place_button(bg_frame, 410, 520, 'DESIGN IMAGES/MAIN APPLICATION WINDOW/8. Start Recognition (300 × 90px).png', command=lambda: print('start recognition button clicked'))
        _place_button(bg_frame, 849, 520, 'DESIGN IMAGES/MAIN APPLICATION WINDOW/11. Save image (300 × 90px).png', command=lambda: print('save image button clicked'))
        _place_button(bg_frame, 849, 625, 'DESIGN IMAGES/MAIN APPLICATION WINDOW/12. Settings (300 × 90px).png', command=_show_settings_window)

        _place_image(bg_frame, 200, 32, 'DESIGN IMAGES/MAIN APPLICATION WINDOW/3. Title (800 × 52px).png')
        _place_image(bg_frame, 75, 90, 'DESIGN IMAGES/MAIN APPLICATION WINDOW/4. Uploaded image (640 × 420px).png')
        _place_image(bg_frame, 850, 100, 'DESIGN IMAGES/MAIN APPLICATION WINDOW/5. Output (300 × 90px).png')
        _place_image(bg_frame, 850, 210, 'DESIGN IMAGES/MAIN APPLICATION WINDOW/6. Percentage output (300 × 300px).png')
        _place_image(bg_frame, 75, 625, 'DESIGN IMAGES/MAIN APPLICATION WINDOW/10. Instructions (640 x 100px).png')


if __name__ == "__main__":
    testObj = RecognitionApplication()
    testObj.geometry('1200x800')
    testObj.title('Car recognition application')
    testObj.mainloop()
