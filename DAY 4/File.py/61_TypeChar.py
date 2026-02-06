import PySimpleGUI as sg

sg.theme('BluePurple')

layout = [
    [sg.Input(key='-IN-')],
    [sg.Button('Show'), sg.Button('Exit')],
    [sg.Text('', key='-OUTPUT-')]
]

window = sg.Window('Pattern 28', layout)

while True:
    event, values = window.read()

    if event in (sg.WINDOW_CLOSED, 'Exit'):
        break

    if event == 'Show':
        window['-OUTPUT-'].update(values['-IN-'])

window.close()
