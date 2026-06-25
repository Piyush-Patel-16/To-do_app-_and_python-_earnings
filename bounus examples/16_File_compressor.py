import zipfile
import FreeSimpleGUI as sg

label = sg.Text("Select file to compress:")
input_box = sg.InputText(tooltip = "Select file to compress")
choose_button = sg.Button("Choose")

label2 = sg.Text("Select destination folder:")
input_box2 = sg.InputText(tooltip = "Select destination folder")
choose_button2 = sg.Button("Choose")

compress_button = sg.Button("Compress")

window = sg.Window("FileZipper", 
layout=[                     
[label,input_box,choose_button],
[label2,input_box2,choose_button2],[compress_button]
]
)

window.read()
window.close()


