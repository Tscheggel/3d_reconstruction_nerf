import os
import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path

def start_renaming():
    # 1. GUI Fenster verstecken
    root = tk.Tk()
    root.withdraw()

    # 2. Ordner-Dialog öffnen
    folder_selected = filedialog.askdirectory(title="Wähle den Ordner mit den .jpeg Bildern")

    if not folder_selected:
        print("Abgebrochen.")
        return

    base_path = Path(folder_selected)
    count = 0

    # 3. Umbenennung Logik
    for file_path in base_path.iterdir():
        if file_path.is_file() and file_path.suffix.lower() == '.jpeg':
            new_name = file_path.with_suffix('.jpg')
            
            # Falls die .jpg Datei schon existiert, überspringen oder umbenennen
            if not new_name.exists():
                file_path.rename(new_name)
                count += 1
            else:
                print(f"Übersprungen: {new_name.name} existiert bereits.")

    # 4. Erfolgsmeldung
    messagebox.showinfo("Fertig", f"{count} Dateien wurden erfolgreich zu .jpg umbenannt.")
    root.destroy()

if __name__ == "__main__":
    start_renaming()