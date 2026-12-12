
import tkinter as tk
from tkinter import messagebox
import ast
import operator

# Safe mathematical operations
operations = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.UAdd: operator.pos,
    ast.USub: operator.neg
}

def safe_calculate(expression):
    tree = ast.parse(expression, mode="eval")

    def evaluate(node):
        if isinstance(node, ast.Expression):
            return evaluate(node.body)

        if isinstance(node, ast.Constant):
            if type(node.value) in (int, float):
                return node.value
            raise ValueError("Invalid number")

        if isinstance(node, ast.BinOp):
            op = type(node.op)

            if op not in operations:
                raise ValueError("Invalid operation")

            return operations[op](
                evaluate(node.left),
                evaluate(node.right)
            )

        if isinstance(node, ast.UnaryOp):
            op = type(node.op)

            if op not in operations:
                raise ValueError("Invalid operation")

            return operations[op](evaluate(node.operand))

        raise ValueError("Invalid expression")

    return evaluate(tree)


# Button functions
def button_click(value):
    display.insert(tk.END, value)

def clear_display():
    display.delete(0, tk.END)

def delete_last():
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current[:-1])

def calculate():
    try:
        expression = display.get()

        if not expression:
            return

        result = safe_calculate(expression)

        if not isinstance(result, (int, float)):
            raise ValueError("Invalid result")

        if not abs(result) < float("inf"):
            raise ValueError("Invalid result")

        display.delete(0, tk.END)
        display.insert(0, str(result))

    except ZeroDivisionError:
        display.delete(0, tk.END)
        display.insert(0, "Cannot divide by zero")

    except Exception:
        display.delete(0, tk.END)
        display.insert(0, "Error")


# Main window
root = tk.Tk()
root.title("Python Calculator")
root.geometry("360x520")
root.resizable(False, False)
root.configure(bg="#172033")

# Heading
heading = tk.Label(
    root,
    text="MY CALCULATOR",
    font=("Arial", 20, "bold"),
    bg="#172033",
    fg="white"
)
heading.pack(pady=15)

# Display screen
display = tk.Entry(
    root,
    font=("Arial", 25),
    justify="right",
    bg="#F5F5F5",
    fg="#111111",
    bd=8,
    relief="sunken"
)
display.pack(
    padx=15,
    pady=15,
    ipady=15,
    fill="x"
)

# Button layout
buttons = [
    ["C", "DEL", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["00", "0", ".", "="]
]

button_frame = tk.Frame(root, bg="#172033")
button_frame.pack(padx=10, pady=10)

for row_index, row in enumerate(buttons):

    for col_index, value in enumerate(row):

        if value == "C":
            command = clear_display

        elif value == "DEL":
            command = delete_last

        elif value == "=":
            command = calculate

        else:
            command = lambda v=value: button_click(v)

        color = "#FF9800" if value in [
            "/", "*", "-", "+", "="
        ] else "#E5E7EB"

        button = tk.Button(
            button_frame,
            text=value,
            font=("Arial", 17, "bold"),
            width=6,
            height=2,
            bg=color,
            fg="#111111",
            activebackground="#FFC107",
            command=command,
            relief="raised",
            bd=3
        )

        button.grid(
            row=row_index,
            column=col_index,
            padx=4,
            pady=5
        )

# Keyboard support
def keyboard_input(event):
    if event.char in "0123456789.+-*/%":
        button_click(event.char)

    elif event.keysym == "Return":
        calculate()

    elif event.keysym == "BackSpace":
        delete_last()

    elif event.keysym == "Escape":
        clear_display()

root.bind("<Key>", keyboard_input)

# Start application
root.mainloop()
