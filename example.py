def setvalue (dict, key):
    dict[key] = 1
    return dict


button_frames = {}
button_frames['start_button'] = None
print('Before: {}'.format(button_frames))

setvalue(button_frames, 'start_button')
print('After: {}'.format(button_frames))

# import json
#
# with open('resources.json') as file:
#     data = json.load(file)
#     # print(data)
#     print(data['image_paths']['background_image'])

# import tkinter as tk
#
# root = tk.Tk()
# root.title("Game")
#
# frame = tk.Frame(root)
# frame.pack()
#
# canvas = tk.Canvas(frame, bg="purple", width=700, height=400)
# canvas.pack()
#
# background = tk.PhotoImage(file='DESIGN IMAGES/MAIN MENU/5. Start.png')
# canvas.create_image(350, 200, image=background)
#
# root.mainloop()

# from tkinter import *
# from tkinter.ttk import *
# master = Tk()
# master.geometry("200x200")
#
#
# def openNewWindow():
#     newWindow = Toplevel(master)
#
#     newWindow.title("New Window")
#
#     newWindow.geometry("200x200")
#
#     Label(newWindow, text="This is a new window").pack()
#
#
# label = Label(master, text="This is the main window")
#
# label.pack(pady=10)
#
# btn = Button(master, text="Click to open a new window", command=openNewWindow)
# btn.pack(pady=10)
#
# mainloop()

# start_btn_frame = tk.Frame(bg_frame)
# start_btn_frame.place(x=750, y=30)
#
# start_btn_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/5. Start (400 × 135px).png')
# start_lbl = tk.Label()
# start_lbl.image = start_btn_img
# start_lbl.pack()
# start_btn = tk.Button(start_btn_frame, image=start_btn_img, borderwidth=0, command=lambda: controller.show_frame(Main_application_window))
# start_btn.pack()

# processed_btn_img_frame = tk.Frame(bg_frame)
# processed_btn_img_frame.place(x=750, y=200)
#
# processed_btn_img = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/6. Processed images (400 × 135px).png')
# processed_img_lbl = tk.Label()
# processed_img_lbl.image = processed_btn_img
# processed_img_lbl.pack()
# processed_btn = tk.Button(processed_btn_img_frame, image=processed_btn_img, borderwidth=0, command=lambda: print('processed images button click'))
# processed_btn.pack()

# settings_btn_img_frame = tk.Frame(bg_frame)
# settings_btn_img_frame.place(x=750, y=370)
#
# settings_btn_image = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/7. Settings (400 × 135px).png')
# settings_img_lbl = tk.Label()
# settings_img_lbl.image = settings_btn_image
# settings_img_lbl.pack()
# settings_img_btn = tk.Button(settings_btn_img_frame, image=settings_btn_image, borderwidth=0, command=ShowSettingsWindow)
# settings_img_btn.pack()

# exit_btn_img_frame = tk.Frame(bg_frame)
# exit_btn_img_frame.place(x=750, y=540)
#
# exit_btn_image = tk.PhotoImage(master=parent, file='DESIGN IMAGES/MAIN MENU/8. Exit (400 x 135px).png')
# exit_btn_image_lbl = tk.Label()
# exit_btn_image_lbl.image = exit_btn_image
# exit_btn_image_lbl.pack()
# exit_btn = tk.Button(exit_btn_img_frame, image=exit_btn_image, borderwidth=0, command=lambda: sys.exit())
# exit_btn.pack()