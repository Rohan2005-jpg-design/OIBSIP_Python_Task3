import tkinter as tk
from tkinter import messagebox
import random
import string
def generate_password():
    length = length_var.get()

    if length < 8:
        messagebox.showerror("Error", "Password length must be at least 8")
        return

    characters = ""

    if upper_var.get():
        characters += string.ascii_uppercase
    if lower_var.get():
        characters += string.ascii_lowercase
    if digit_var.get():
        characters += string.digits
    if special_var.get():
        characters += string.punctuation

    if not characters:
        messagebox.showerror("Error", "Select at least one option")
        return

    password = ''.join(random.choice(characters) for _ in range(length))
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)
def copy_password():
    password = password_entry.get()
    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        messagebox.showinfo("Copied", "Password copied to clipboard")

root = tk.Tk()
root.title("Advanced Password Generator")
root.geometry("400x420")
root.resizable(False, False)
length_var = tk.IntVar(value=12)
upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
digit_var = tk.BooleanVar(value=True)
special_var = tk.BooleanVar(value=True)
tk.Label(root, text="Password Generator", font=("Arial", 16, "bold")).pack(pady=10)

tk.Label(root, text="Password Length").pack()
tk.Spinbox(root, from_=8, to=32, textvariable=length_var, width=5).pack(pady=5)

tk.Checkbutton(root, text="Include Uppercase Letters", variable=upper_var).pack(anchor="w", padx=50)
tk.Checkbutton(root, text="Include Lowercase Letters", variable=lower_var).pack(anchor="w", padx=50)
tk.Checkbutton(root, text="Include Numbers", variable=digit_var).pack(anchor="w", padx=50)
tk.Checkbutton(root, text="Include Special Characters", variable=special_var).pack(anchor="w", padx=50)

tk.Button(root, text="Generate Password", command=generate_password, bg="green", fg="white").pack(pady=15)

password_entry = tk.Entry(root, width=30, font=("Arial", 12))
password_entry.pack(pady=5)

tk.Button(root, text="Copy to Clipboard", command=copy_password, bg="blue", fg="white").pack(pady=10)

tk.Label(root, text="Security Tip:\nUse unique passwords for each site",
         fg="gray").pack(pady=10)

root.mainloop()
