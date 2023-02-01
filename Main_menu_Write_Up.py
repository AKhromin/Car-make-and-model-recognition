# Imports needed for handling configuration of user screens in tkinter and json files
import tkinter as tk
import Main_application_window


class MainMenu(tk.Frame):
    button_frames = {}  # dictionary list for frames containing all buttons in the MainMenu window

    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        # Initialise the dictionary list of buttons, with None values
        self.button_frames['start_button'] = None
        self.button_frames['processed_images_button'] = None
        self.button_frames['settings_button'] = None
        self.button_frames['exit_button'] = None

        # background frame where all other button frames and image frames are placed in
        bg_frame = tk.Frame(self, width=1200, height=800)
        bg_frame.pack()

        # placing of the background image in the background frame
        bg_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/3. Main menu background.png')
        bg_img_lbl = tk.Label(bg_frame, image=bg_img)
        bg_img_lbl.image = bg_img
        bg_img_lbl.pack()

        # placing start image in background frame - checking if button works
        # img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/5. Start (400 × 135px).png')
        # img_lbl = tk.Label(bg_frame)
        # img_lbl.image = img
        # img_lbl.pack()
        # img_btn = tk.Button(bg_frame, image=img, command=print('start button clicked'))
        # img_btn.pack()

        # function needed to place a button within the frame passed as a parameter
        def _place_button(parent_frame, button_name, f_width, f_height, path, command):
            self.button_frames[button_name] = tk.Frame(parent_frame)
            self.button_frames[button_name].place(x=f_width, y=f_height)

            img = tk.PhotoImage(master=parent, file=path)
            img_lbl = tk.Label()
            img_lbl.image = img
            img_lbl.pack()
            img_btn = tk.Button(self.button_frames[button_name], image=img, borderwidth=0, command=command)
            img_btn.pack()

        # function needed to place an image within the frame passed as a parameter
        def _place_image(parent_frame, f_width, f_height, path):
            frame = tk.Frame(parent_frame)
            frame.place(x=f_width, y=f_height)

            img = tk.PhotoImage(master=parent, file=path)
            img_lbl = tk.Label(frame, highlightthickness=0, borderwidth=0, image=img)
            img_lbl.image = img
            img_lbl.pack()

        # placing title image in correct location
        _place_image(bg_frame, 50, 30, 'DESIGN IMAGES/MAIN MENU/4. Title (600 × 200px).png')

        # placing all buttons in correct locations
        _place_button(bg_frame, 'start_button', 750, 30, 'DESIGN IMAGES/MAIN MENU/5. Start (400 × 135px).png',
                      command=lambda: print('start button clicked'))
        _place_button(bg_frame, 'processed_images_button', 750, 200, 'DESIGN IMAGES/MAIN MENU/6. Processed images (400 × 135px).png',
                      command=lambda: print('processed images button clicked'))
        _place_button(bg_frame, 'settings_button', 750, 370, 'DESIGN IMAGES/MAIN MENU/7. Settings (400 × 135px).png',
                      command=lambda: print('settings button clicked'))
        _place_button(bg_frame, 'exit_button', 750, 540, 'DESIGN IMAGES/MAIN MENU/8. Exit (400 x 135px).png',
                      command=lambda: sys.exit())


        # _place_button(bg_frame, 'start_button', 750, 30, 'DESIGN IMAGES/MAIN MENU/5. Start (400 × 135px).png',
        #               command=lambda: controller.show_frame(Main_application_window.MainApplicationWindow))
        # _place_button(bg_frame, 'start_button', 750, 30, data['image_paths']['start_button_image'], command=lambda: controller.show_frame(Main_application_window.MainApplicationWindow))
        # _place_button(bg_frame, 'processed_images_button', 750, 200, data['image_paths']['processed_images_button_image'], command=lambda: print('processed images button click'))
        # _place_button(bg_frame, 'settings_button', 750, 370, data['image_paths']['settings_button_image_mm'], command=_show_settings_window)
        # _place_button(bg_frame, 'exit_button', 750, 540, data['image_paths']['exit_button_image'], command=lambda: sys.exit())
        #
        # _place_image(bg_frame, 50, 30, data['image_paths']['main_menu_title_image'])

# Initialise the dictionary list of buttons, with None values
#         self.button_frames['start_button'] = None
#         self.button_frames['processed_images_button'] = None
#         self.button_frames['settings_button'] = None
#         self.button_frames['exit_button'] = None

import sys
import Settings_menu
import Main_application_window

# print("Running constructor for MainMenu", MainMenu.__bases__[0].__name__)

# import json
#
# with open('resources.json') as file:
#     data = json.load(file)
#
#
# bg_img = tk.PhotoImage(master=parent, file=data['image_paths']['background_image'])
# bg_img_lbl = tk.Label(bg_frame, image=bg_img)
# bg_img_lbl.image = bg_img
# bg_img_lbl.pack()

        # def _show_settings_window():
        #     Settings_menu.SettingsWindow()
