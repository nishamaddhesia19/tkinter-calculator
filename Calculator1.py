#tkinter -> Python ki GUI library h 
from tkinter import *

# Main window
root = Tk()
root.title("Simple Calculator")
root.geometry("300x400")

# Entry box
entry = Entry(root, width=20, font=("Arial", 18), borderwidth=5, justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# Function to click button
def button_click(value):
    entry.insert(END, value)

# Function to clear entry
def clear():
    entry.delete(0, END)

# Function to calculate result
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, END)
        entry.insert(0, result)
    except:
        entry.delete(0, END)
        entry.insert(0, "Error")

# Buttons
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

row = 1
col = 0

for button in buttons:
    if button == '=':
        b = Button(root, text=button, width=5, height=2,
                command=calculate)
    else:
        b = Button(root, text=button, width=5, height=2,
                command=lambda x=button: button_click(x))

    b.grid(row=row, column=col, padx=5, pady=5)
    col += 1

    if col > 3:
        col = 0
        row += 1

# Clear button
clear_btn = Button(root, text="C", width=22, height=2, command=clear)
clear_btn.grid(row=row, column=0, columnspan=4, padx=5, pady=5)

# Run app
root.mainloop()