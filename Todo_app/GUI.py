import functions
import FreeSimpleGUI as sg


label = sg.Text("Type in a to-do")
input_box = sg.InputText(tooltip = "Enter to-do")
add_button = sg.Button("Add")

window = sg.Window("My To-do App", layout=[[label],[input_box,add_button]])

# If we were to remove the brackets around the inner lists, it would cause an error because the layout parameter expects a list of lists. Each inner list represents a row in the window, and each element in the inner list represents a GUI element that will be displayed in that row.

# And suppose if we have passed asimple string or number insted of a widget of FreeSimpleGUI, it would also cause an error because the layout parameter expects GUI elements, not plain strings or numbers. The GUI elements are objects that have specific properties and methods that allow them to be displayed and interacted with in the window.

# The layout has to be a list of lists, where each inner list represents a row in the window. Each element in the inner list represents a GUI element (like Text, Input, Button, etc.) that will be displayed in that row.


window.read()

print("Hello, World!") 
# The program will halt here until the user closes the window or clicks the "Add" button. After that, it will print "Hello, World!" to the console.
window.close()
