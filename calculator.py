import tkinter as tk
import math

# Create main window
root = tk.Tk()
root.title("Advanced Calculator")
root.geometry("350x500")
root.configure(bg="#1e1e1e")

# Entry display
entry = tk.Entry(root, width=25, font=("Arial", 20), bd=5, relief="ridge", justify="right")
entry.grid(row=0, column=0, columnspan=5, pady=10)

# History box
history = tk.Text(root, height=5, width=40, bg="#2d2d2d", fg="white")
history.grid(row=1, column=0, columnspan=5)

# Functions
def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        expression = entry.get()
        result = eval(expression)
        entry.delete(0, tk.END)
        entry.insert(0, result)

        # Save to history
        history.insert(tk.END, f"{expression} = {result}\n")
        history.see(tk.END)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Scientific functions
def sin():
    entry.insert(tk.END, "math.sin(")

def cos():
    entry.insert(tk.END, "math.cos(")

def tan():
    entry.insert(tk.END, "math.tan(")

def log():
    entry.insert(tk.END, "math.log10(")

def sqrt():
    entry.insert(tk.END, "math.sqrt(")

# Button style
btn_style = {"width": 5, "height": 2, "bg": "#333", "fg": "white"}

# Buttons layout
buttons = [
    ('7',2,0), ('8',2,1), ('9',2,2), ('/',2,3), ('C',2,4),
    ('4',3,0), ('5',3,1), ('6',3,2), ('*',3,3), ('(',3,4),
    ('1',4,0), ('2',4,1), ('3',4,2), ('-',4,3), (')',4,4),
    ('0',5,0), ('.',5,1), ('+',5,2), ('=',5,3)
]

# Create buttons
for (text, row, col) in buttons:
    if text == "=":
        tk.Button(root, text=text, command=calculate, **btn_style)\
            .grid(row=row, column=col)
    elif text == "C":
        tk.Button(root, text=text, command=clear, **btn_style)\
            .grid(row=row, column=col)
    else:
        tk.Button(root, text=text, command=lambda t=text: click(t), **btn_style)\
            .grid(row=row, column=col)

# Scientific buttons
tk.Button(root, text="sin", command=sin, **btn_style).grid(row=6, column=0)
tk.Button(root, text="cos", command=cos, **btn_style).grid(row=6, column=1)
tk.Button(root, text="tan", command=tan, **btn_style).grid(row=6, column=2)
tk.Button(root, text="log", command=log, **btn_style).grid(row=6, column=3)
tk.Button(root, text="√", command=sqrt, **btn_style).grid(row=6, column=4)

root.mainloop()
# I added the comments for maintianance and readability 
# this one is my first python application that i have done and it will not e the last 
#all rights for Ahmed Mohamed Abdi 25\BCC\BU\R\0006

