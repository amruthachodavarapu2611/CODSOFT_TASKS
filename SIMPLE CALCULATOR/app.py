import tkinter as tk
from tkinter import messagebox

# Function for calculation
def calculate(operation):
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())

        if operation == "+":
            result = num1 + num2

        elif operation == "-":
            result = num1 - num2

        elif operation == "*":
            result = num1 * num2

        elif operation == "/":
            if num2 == 0:
                messagebox.showerror("Error", "Cannot divide by zero!")
                return
            result = num1 / num2

        # Remove .0 if result is a whole number
        if result == int(result):
            result = int(result)

        # Display result
        result_label.config(text=f"Result: {result}")

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers!")

# Create Window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("350x300")
root.resizable(False, False)

# Heading
title = tk.Label(root, text="Simple Calculator",
                 font=("Arial", 18, "bold"))
title.pack(pady=10)

# First Number
tk.Label(root, text="First Number:", font=("Arial", 12)).pack()
entry1 = tk.Entry(root, font=("Arial", 12))
entry1.pack(pady=5)

# Second Number
tk.Label(root, text="Second Number:", font=("Arial", 12)).pack()
entry2 = tk.Entry(root, font=("Arial", 12))
entry2.pack(pady=5)

# Buttons Frame
frame = tk.Frame(root)
frame.pack(pady=15)

tk.Button(frame, text="+", width=6,
          command=lambda: calculate("+")).grid(row=0, column=0, padx=5)

tk.Button(frame, text="-", width=6,
          command=lambda: calculate("-")).grid(row=0, column=1, padx=5)

tk.Button(frame, text="*", width=6,
          command=lambda: calculate("*")).grid(row=0, column=2, padx=5)

tk.Button(frame, text="/", width=6,
          command=lambda: calculate("/")).grid(row=0, column=3, padx=5)

# Result Label
result_label = tk.Label(root,
                        text="Result:",
                        font=("Arial", 14, "bold"))
result_label.pack(pady=20)

# Run Window
root.mainloop()