import PySimpleGUI as sg
import os

# Kolom kiri (folder & list file)
file_list_column = [
    [
        sg.Input(size=(25, 1), enable_events=True, key="-FOLDER-"),
        sg.FolderBrowse()
    ],
    [
        sg.Listbox(
            values=[],
            enable_events=True,
            size=(40, 20),
            key="-FILE LIST-"
        )
    ],
]

# Kolom kanan (image viewer)
image_viewer_column = [
    [sg.Text("Pilih gambar dari daftar")],
    [sg.Text(size=(40, 1), key="-TOUT-")],
    [sg.Image(key="-IMAGE-")]
]

# Layout utama
layout = [
    [
        sg.Column(file_list_column),
        sg.VSeparator(),
        sg.Column(image_viewer_column),
    ]
]

window = sg.Window("Image Viewer", layout)

# Event Loop
while True:
    event, values = window.read()

    if event in (sg.WINDOW_CLOSED, "Exit"):
        break

    # Folder dipilih
    if event == "-FOLDER-":
        folder = values["-FOLDER-"]
        try:
            file_list = os.listdir(folder)
        except Exception:
            file_list = []

        fnames = [
            f for f in file_list
            if os.path.isfile(os.path.join(folder, f))
            and f.lower().endswith((".png", ".gif", ".jpg", ".jpeg"))
        ]

        window["-FILE LIST-"].update(fnames)

    # File dipilih
    elif event == "-FILE LIST-":
        try:
            filename = os.path.join(values["-FOLDER-"], values["-FILE LIST-"][0])
            window["-TOUT-"].update(filename)
            window["-IMAGE-"].update(filename=filename)
        except Exception as e:
            print("Error:", e)

window.close()
