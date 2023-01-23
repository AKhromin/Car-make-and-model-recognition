import tkinter as tk
import json
from tkinter import filedialog as fd

with open('resources.json') as file:
    data = json.load(file)

folder_path = ''


class SettingsWindow:
    button_frames = {}

    def __init__(self, parent=None):
        self.folder_path_entry = None
        SettingsWindow = tk.Toplevel(master=parent)
        SettingsWindow.title('Settings')
        SettingsWindow.geometry('1200x800')

        self.button_frames['browse_button'] = None

        bg_frame = tk.Frame(SettingsWindow, width=1200, height=800)
        bg_frame.pack()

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

        def _place_entry(parent_frame, f_width, f_height):
            frame = tk.Frame(parent_frame)
            frame.place(x=f_width, y=f_height)

            # self.folder_path_entry = tk.Entry(frame, bd=100, width=35, borderwidth=10, font=('Georgia 20'))
            self.folder_path_entry = tk.Entry(frame, bd=100, width=35, borderwidth=10, font=('Terminal 20'))
            self.folder_path_entry.pack()
            # folder_path_entry = tk.Entry(SettingsWindow, bd=10)

        def _place_label(parent_frame, f_width, f_height, path):
            frame = tk.Frame(parent_frame)
            frame.place(x=f_width, y=f_height)
            file_txt = ("Folder location set to:'{}'                  ".format(str(path)))
            file_lbl = tk.Label(frame, text=file_txt)
            file_lbl.pack()

        # folder_path_entry.place(x=0, y=0)
        # folder_path_entry.pack(side='top', fill='both', expand=1)

        def open_finder():
            folder_path = fd.askdirectory()
            print(folder_path)
            _place_label(SettingsWindow, 650, 220, folder_path)

        def get_input():
            input = self.folder_path_entry.get()
            folder_path = input
            print(folder_path)
            _place_label(SettingsWindow, 650, 220, folder_path)

        _place_image(SettingsWindow, 0, 0, data['image_paths']['background_image'])
        _place_image(SettingsWindow, 200, 110, data['image_paths']['folder_path_image'])
        # _place_button(SettingsWindow, 400, 280, data['image_paths']['confirm_button_image'], command=lambda: get_input())
        _place_button(SettingsWindow, 400, 280, data['image_paths']['confirm_button_image'], command=lambda: get_input())
        _place_button(SettingsWindow, 400, 450, data['image_paths']['browse_button_image'], command=lambda: open_finder())
        # _place_button(SettingsWindow, 400, 450, data['image_paths']['browse_button_image'], command=lambda: print('browse button clicked'))
        _place_entry(SettingsWindow, 650, 160)
