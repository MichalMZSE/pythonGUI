import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Combobox Test")
root.geometry("300x150")

combo = ttk.Combobox(root, values=["Opcja 1", "Opcja 2", "Opcja 3"], state="readonly")
combo.pack(pady=10)

label = ttk.Label(root, text="Wybór: ")
label.pack(pady=10)


def show_selection(event):
    label.config(text=f"Wybór: {combo.get()}")


combo.bind("<<ComboboxSelected>>", show_selection)

root.mainloop()
