import sys
import tkinter as tk
import json
from tkinter import ttk
# from PIL import Image, ImageTk

with open('resources.json') as file:
    data = json.load(file)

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

        bg_img = tk.PhotoImage(file=data['image_paths']['background_image'])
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

        _place_button(30, 30, data['image_paths']['start_button_image'], command=lambda: print('start button clicked in settings'))


class MainMenu(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        def _show_settings_window():
            SettingsWindow()

        bg_frame = tk.Frame(self, width=1200, height=800)
        bg_frame.pack()

        bg_img = tk.PhotoImage(master=parent, file=data['image_paths']['background_image'])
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

        _place_button(bg_frame, 750, 30, data['image_paths']['start_button_image'], command=lambda: controller.show_frame(MainApplicationWindow))
        _place_button(bg_frame, 750, 200, data['image_paths']['processed_images_button'], command=lambda: print('processed images button click'))
        _place_button(bg_frame, 750, 370, data['image_paths']['settings_button_image'], command=_show_settings_window)
        _place_button(bg_frame, 750, 540, data['image_paths']['exit_button_image'], command=lambda: sys.exit())

        _place_image(bg_frame, 50, 30, data['image_paths']['main_menu_title_image'])


class MainApplicationWindow(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        def _show_settings_window():
            SettingsWindow()

        bg_frame = tk.Frame(self, width=1200, height=800)
        bg_frame.pack()

        bg_img = tk.PhotoImage(master=parent, file=data['image_paths']['background_image'])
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

        _place_button(bg_frame, 30, 30, data['image_paths']['back_image'], command=lambda: controller.show_frame(MainMenu))
        _place_button(bg_frame, 75, 520, data['image_paths']['upload_image'], command=lambda: print('upload image button clicked'))
        _place_button(bg_frame, 410, 520, data['image_paths']['start_recognition_image'], command=lambda: print('start recognition button clicked'))
        _place_button(bg_frame, 849, 520, data['image_paths']['save_image'], command=lambda: print('save image button clicked'))
        _place_button(bg_frame, 849, 625, data['image_paths']['settings_image'], command=_show_settings_window)

        _place_image(bg_frame, 200, 32, data['image_paths']['main_application_title_image'])
        _place_image(bg_frame, 75, 90, data['image_paths']['uploaded_image'])
        _place_image(bg_frame, 850, 100, data['image_paths']['output_image'])
        _place_image(bg_frame, 850, 210, data['image_paths']['percentage_output_image'])
        _place_image(bg_frame, 75, 625, data['image_paths']['instructions_image'])


if __name__ == "__main__":
    testObj = RecognitionApplication()
    testObj.geometry('1200x800')
    testObj.title('Car recognition application')
    testObj.mainloop()
