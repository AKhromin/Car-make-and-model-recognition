# add more comments

# Imports needed for switching between windows and allows use of json files
import tkinter as tk
import json
import Main_menu_write_up
from tkinter import filedialog as fd

# Loads image paths into file
with open('resources.json') as file:
    data = json.load(file)


class MainApplicationWindow(tk.Frame):
    button_frames = {}  # dictionary list for frames containing all buttons in the MainApplicationWindow

    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        # print("Running constructor for Main Application Window")
        self.button_frames['back_button'] = None
        self.button_frames['upload_image_button'] = None
        self.button_frames['start_recognition_button'] = None
        self.button_frames['save_image_button'] = None
        self.button_frames['settings_button'] = None

        bg_frame = tk.Frame(self, width=1200, height=800)
        bg_frame.pack()

        bg_img = tk.PhotoImage(master=parent, file=data['image_paths']['background_image'])
        bg_img_lbl = tk.Label(bg_frame, image=bg_img)
        bg_img_lbl.image = bg_img
        bg_img_lbl.place(x=0, y=0)

        # function needed to place a button within the frame passed as a parameter
        def _place_button(parent_frame, f_width, f_height, path, command):
            frame = tk.Frame(parent_frame)
            frame.place(x=f_width, y=f_height)

            img = tk.PhotoImage(master=parent, file=path)
            img_lbl = tk.Label()
            img_lbl.image = img
            img_lbl.pack()
            img_btn = tk.Button(frame, image=img, borderwidth=0, command=command)
            img_btn.pack()

        # function needed to place an image within the frame passed as a parameter
        def _place_image(parent_frame, f_width, f_height, path):
            frame = tk.Frame(parent_frame)
            frame.place(x=f_width, y=f_height)

            img = tk.PhotoImage(master=parent, file=path)
            img_lbl = tk.Label(frame, highlightthickness=0, borderwidth=0, image=img)
            img_lbl.image = img
            img_lbl.pack()

        def _place_uploaded_image(parent_frame, f_width, f_height, path):
            frame = tk.Frame(parent_frame)
            frame.place(x=f_width, y=f_height)

            image = Image.open(path)
            print(image.size)
            new_image = image.resize((600, 400))
            new_image.save('new_image.png')
            print(new_image.size)

            img = tk.PhotoImage(master=parent, file='new_image.png')
            img_lbl = tk.Label(frame, highlightthickness=0, borderwidth=0, image=img)
            img_lbl.image = img
            img_lbl.pack()

            os.remove('new_image.png')

        def _place_label(parent_frame, f_width, f_height):
            frame = tk.Frame(parent_frame)
            frame.place(x=f_width, y=f_height)
            file_txt = (":'{}'                  ".format(str()))
            file_lbl = tk.Label(frame, text=file_txt)
            file_lbl.pack()

        def open_finder():
            # function used to open the file explorer of the OS and get the file path of the image the user chooses
            image_file = fd.askopenfilename()
            print(image_file)

            _place_uploaded_image(bg_frame, 100, 100, image_file)

        def save_image():
            # Check whether there is a folder to save to
            if Settings_menu.SettingsWindow.folder_path == '':
                print('path: {}'.format(Settings_menu.SettingsWindow.folder_path))
                mb.showerror(title='Folder path error',
                             message='There is no folder to save the images to configured in settings. \n '
                                     'Go to the settings menu to set the folder path ')
            else:
                filepath = Settings_menu.SettingsWindow.folder_path + 'BMW X5'
                pathlib.Path(filepath).touch()
                mb.showinfo(title='Saved image to folder path in settings')

        def start_recognition():
            print('start recognition button clicked')

        _place_button(bg_frame, 30, 30, data['image_paths']['back_button_image'],
                      command=lambda: controller.show_frame(Main_menu_write_up.MainMenu))
        _place_button(bg_frame, 75, 520, data['image_paths']['upload_image_button_image'],
                      command=lambda: open_finder())
        _place_button(bg_frame, 410, 520, data['image_paths']['start_recognition_button_image'],
                      command=lambda: print('start recognition button clicked'))
        _place_button(bg_frame, 849, 520, data['image_paths']['save_button_image'],
                      command=lambda: print('save image button clicked'))
        _place_button(bg_frame, 849, 625, data['image_paths']['settings_button_image_ma'],
                      command=lambda: print('settings button clicked'))

        _place_image(bg_frame, 200, 32, data['image_paths']['main_application_title_image'])
        _place_image(bg_frame, 75, 90, data['image_paths']['uploaded_image'])
        _place_image(bg_frame, 850, 100, data['image_paths']['output_image'])
        _place_image(bg_frame, 850, 210, data['image_paths']['percentage_output_image'])
        _place_image(bg_frame, 75, 625, data['image_paths']['instructions_image'])


        # _place_button(bg_frame, 75, 520, data['image_paths']['upload_image_button_image'], command=lambda: open_finder())
        # _place_button(bg_frame, 410, 520, data['image_paths']['start_recognition_button_image'], command=lambda: start_recognition())
        # _place_button(bg_frame, 849, 520, data['image_paths']['save_button_image'], command=lambda: save_image())
        # _place_button(bg_frame, 849, 625, data['image_paths']['settings_button_image_ma'], command=lambda: _show_settings_window())
        #



# from tkinter import filedialog as fd
from tkinter import messagebox as mb
from PIL import Image
import os
import pathlib

# image_file = ''

import Settings_menu


def _show_settings_window():
    Settings_menu.SettingsWindow()
