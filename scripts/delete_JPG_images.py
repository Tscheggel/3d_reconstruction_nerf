import os
import tkinter as tk
from tkinter import filedialog, messagebox

def delete_all_jpgs():
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    # Ordner abfragen
    target_dir = filedialog.askdirectory(title="ORDNER WÄHLEN: Alle JPGs darin werden UNWIDERRUFLICH gelöscht!")
    if not target_dir:
        return

    # Sicherheitsabfrage
    confirm = messagebox.askyesno("Bist du sicher?", 
                                  f"Möchtest du wirklich ALLE JPG/JPEG Dateien in\n{target_dir}\nlöschen?")
    if not confirm:
        return

    count = 0
    extensions = ['.jpg', '.jpeg', '.JPG', '.JPEG']

    for filename in os.listdir(target_dir):
        if any(filename.endswith(ext) for ext in extensions):
            try:
                os.remove(os.path.join(target_dir, filename))
                print(f"Gelöscht: {filename}")
                count += 1
            except Exception as e:
                print(f"Fehler bei {filename}: {e}")

    messagebox.showinfo("Fertig", f"Säuberung abgeschlossen.\n{count} JPG-Dateien wurden entfernt.")
    root.destroy()

if __name__ == "__main__":
    delete_all_jpgs()