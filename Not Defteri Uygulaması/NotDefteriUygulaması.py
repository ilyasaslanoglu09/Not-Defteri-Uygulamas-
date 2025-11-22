import tkinter as tk
from tkinter import filedialog

# --- Pencere ---
root = tk.Tk()
root.title("Benim Not Defterim")
root.geometry("600x600")

# --- Yazı Alanı ---
text_area = tk.Text(root, font=("Arial", 14))
text_area.pack(expand=True, fill="both")

# --- Dosya İşlevleri ---
current_file = None

def new_file():
    global current_file
    current_file = None
    text_area.delete(1.0, tk.END)

def open_file():
    global current_file
    file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
    if file_path:
        current_file = file_path
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()
            text_area.delete(1.0, tk.END)
            text_area.insert(tk.END, content)

def save_file():
    global current_file
    if current_file:
        with open(current_file, "w", encoding="utf-8") as file:
            file.write(text_area.get(1.0, tk.END))
    else:
        save_as_file()

def save_as_file():
    global current_file
    file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Files", "*.txt")])
    if file_path:
        current_file = file_path
        save_file()

# --- Menü ---
menu_bar = tk.Menu(root)

file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Yeni", command=new_file)
file_menu.add_command(label="Aç", command=open_file)
file_menu.add_command(label="Kaydet", command=save_file)
file_menu.add_command(label="Farklı Kaydet", command=save_as_file)
file_menu.add_separator()
file_menu.add_command(label="Çıkış", command=root.quit)

menu_bar.add_cascade(label="Dosya", menu=file_menu)
root.config(menu=menu_bar)

# --- Pencereyi çalıştır ---
root.mainloop()
