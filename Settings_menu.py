import tkinter as tk
import json

with open('resources.json') as file:
    data = json.load(file)

folder_path = ''


class SettingsWindow:
    button_frames = {}

    def __init__(self, parent=None):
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

        folder_path_entry = tk.Entry(SettingsWindow, bd=10)
        folder_path_entry.place(x=0, y=0)
        # folder_path_entry.pack(side='top', fill='both', expand=1)

        def get_input():
            input = folder_path_entry.get()
            print(input)

        _place_image(SettingsWindow, 0, 0, data['image_paths']['background_image'])
        _place_image(SettingsWindow, 200, 110, data['image_paths']['folder_path_image'])
        _place_button(SettingsWindow, 400, 280, data['image_paths']['confirm_button_image'], command=lambda: get_input())
        # _place_button(SettingsWindow, 400, 280, data['image_paths']['confirm_button_image'], command=lambda: print('confirm button clicked'))
        _place_button(SettingsWindow, 400, 450, data['image_paths']['browse_button_image'], command=lambda: print('browse button clicked'))


        # _place_image(SettingsWindow, 50, 30, data['image_paths']['folder_path_image'])
        # folder_path_entry = tk.Entry(SettingsWindow)
        # folder_path_entry.pack()
        #
        # def get_input():
        #     input = folder_path_entry.get()
        #     print(input)
        #
        # button1 = tk.Button(SettingsWindow, text='Confirm', command=get_input)
        # button1.pack(
