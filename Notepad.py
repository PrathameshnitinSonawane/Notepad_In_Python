import tkinter as tk
from tkinter import filedialog, messagebox

root = tk.Tk()
root.geometry("1000x1000")
root.title("NotePad")

text_area = tk.Text(root, font=("Arial", 14))
text_area.pack(fill="both", expand=True)

# Scrollbar
scroll = tk.Scrollbar(text_area)
scroll.pack(fill="y", side="right")

text_area.config(yscrollcommand=scroll.set)
scroll.config(command=text_area.yview)

# Functions
def new_file():
    text_area.delete(1.0, tk.END)
    root.title("Untitled - Notepad")

def open_file():
    file = filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if file:
        root.title(f"{file} - Notepad")
        text_area.delete(1.0, tk.END)
        with open(file, "r") as f:
            text_area.insert(1.0, f.read())

def save_file():
    file = filedialog.asksaveasfilename(
        initialfile="Untitled.txt",
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if file:
        with open(file, "w") as f:
            f.write(text_area.get(1.0, tk.END))
        root.title(f"{file} - Notepad")

def cut():
    text_area.event_generate("<<Cut>>")

def copy():
    text_area.event_generate("<<Copy>>")

def paste():
    text_area.event_generate("<<Paste>>")

def exit_app():
    if messagebox.askyesno("Exit", "Do you really want to exit?"):
        root.destroy()

# Main menu
menu_bar = tk.Menu(root)
root.config(menu=menu_bar)

# File menu
file_menu = tk.Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="File", menu=file_menu)

file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=exit_app)

# Edit menu
edit_menu = tk.Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="Edit", menu=edit_menu)

edit_menu.add_command(label="Copy", command=copy)
edit_menu.add_command(label="Paste", command=paste)
edit_menu.add_command(label="Cut", command=cut)

# Help menu
help_menu = tk.Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="Help", menu=help_menu)

help_menu.add_command(label="Help", command=lambda: messagebox.showinfo("Notepad", "Notepad created by you"))

root.mainloop()
