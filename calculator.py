import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.resizable(False, False)

# Entry box
entry = tk.Entry(root, font=("Arial", 20), borderwidth=5, relief=tk.RIDGE, justify="right")
entry.pack(fill=tk.BOTH, padx=10, pady=10)

# Function to handle button click
def click(value):
    entry.insert(tk.END, value)

# Function to clear entry
def clear():
    entry.delete(0, tk.END)

# Function to calculate result
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Button layout
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

# Frame for buttons
frame = tk.Frame(root)
frame.pack()

row = 0
col = 0

for button in buttons:
    if button == '=':
        btn = tk.Button(frame, text=button, width=5, height=2,
                        font=("Arial", 16), command=calculate)
    else:
        btn = tk.Button(frame, text=button, width=5, height=2,
                        font=("Arial", 16), command=lambda b=button: click(b))

    btn.grid(row=row, column=col, padx=5, pady=5)

    col += 1
    if col > 3:
        col = 0
        row += 1

# Clear button
clear_btn = tk.Button(root, text="C", width=22, height=2,
                      font=("Arial", 16), command=clear)
clear_btn.pack(pady=10)

# Run application
root.mainloop()
