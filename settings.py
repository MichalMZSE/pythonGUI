import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Ustawienia Systemu")
root.geometry("400x400")

notebook = ttk.Notebook(root)
notebook.pack(expand=True, fill="both")

frame_look = ttk.Frame(notebook)
frame_priv = ttk.Frame(notebook)
notebook.add(frame_look, text="Wygląd")
notebook.add(frame_priv, text="Prywatność")

combo_theme = ttk.Combobox(frame_look, values=["Jasny", "Ciemny", "Systemowy"], state="readonly")
combo_theme.pack(pady=10)

check_contrast = ttk.Checkbutton(frame_look, text="Włącz Wysoki Kontrast")
check_contrast.pack(pady=10)

data_level = tk.StringVar()

radio_all = ttk.Radiobutton(frame_priv, text="Wszystkie", variable=data_level, value="Wszystkie")
radio_an = ttk.Radiobutton(frame_priv, text="Anonimowe", variable=data_level, value="Anonimowe")
radio_none = ttk.Radiobutton(frame_priv, text="Żadne", variable=data_level, value="Żadne")

radio_all.pack(pady=5)
radio_an.pack(pady=5)
radio_none.pack(pady=5)

pbar = ttk.Progressbar(root, mode="indeterminate")
pbar.pack(fill="x", padx=10, pady=10)


def stop_progress():
    pbar.stop()
    print("Ustawienia zapisane!")


def save_settings():
    pbar.start()
    root.after(3000, stop_progress)


btn_save = ttk.Button(root, text="Zapisz Ustawienia", command=save_settings)
btn_save.pack(pady=5)

root.mainloop()
