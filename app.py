import tkinter as tk
from tkinter import messagebox, simpledialog

# ---------------- Main Window ----------------
root = tk.Tk()
root.title("To-Do List Application")
root.geometry("500x500")
root.resizable(False, False)

# ---------------- Task List ----------------
tasks = []

# ---------------- Functions ----------------

def refresh_list():
    listbox.delete(0, tk.END)

    for task in tasks:
        listbox.insert(tk.END, f"{task['task']} - {task['status']}")

def add_task():

    task = task_entry.get()

    if task == "":
        messagebox.showwarning("Warning", "Please enter a task.")
        return

    tasks.append({
        "task": task,
        "status": "Pending"
    })

    task_entry.delete(0, tk.END)

    refresh_list()

def delete_task():

    selected = listbox.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Select a task first.")
        return

    tasks.pop(selected[0])

    refresh_list()

def mark_completed():

    selected = listbox.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Select a task first.")
        return

    tasks[selected[0]]["status"] = "Completed"

    refresh_list()

def update_task():

    selected = listbox.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Select a task first.")
        return

    new_task = simpledialog.askstring(
        "Update Task",
        "Enter New Task"
    )

    if new_task:

        tasks[selected[0]]["task"] = new_task

        refresh_list()

# ---------------- Heading ----------------
heading = tk.Label(
    root,
    text="TO-DO LIST APPLICATION",
    font=("Arial", 18, "bold")
)

heading.pack(pady=10)

# ---------------- Entry ----------------
task_entry = tk.Entry(
    root,
    width=35,
    font=("Arial", 12)
)

task_entry.pack(pady=10)

# ---------------- Add Button ----------------
add_button = tk.Button(
    root,
    text="Add Task",
    width=20,
    command=add_task
)

add_button.pack()

# ---------------- Listbox ----------------
listbox = tk.Listbox(
    root,
    width=55,
    height=12,
    font=("Arial", 12)
)

listbox.pack(pady=15)

# ---------------- Buttons ----------------
update_button = tk.Button(
    root,
    text="Update Task",
    width=15,
    command=update_task
)

update_button.pack(pady=2)

delete_button = tk.Button(
    root,
    text="Delete Task",
    width=15,
    command=delete_task
)

delete_button.pack(pady=2)

complete_button = tk.Button(
    root,
    text="Mark Completed",
    width=15,
    command=mark_completed
)

complete_button.pack(pady=2)

exit_button = tk.Button(
    root,
    text="Exit",
    width=15,
    command=root.destroy
)

exit_button.pack(pady=10)

# ---------------- Run ----------------
root.mainloop()