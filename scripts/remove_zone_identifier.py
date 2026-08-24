import os
import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path

def remove_identifiers():
    # GUI Fenster initialisieren und verstecken
    root = tk.Tk()
    root.withdraw()

    # Ordner-Dialog öffnen
    folder_selected = filedialog.askdirectory(title="Ordner wählen, um Zone.Identifier zu löschen")

    if not folder_selected:
        print("Abgebrochen.")
        return

    count = 0
    # Wir nutzen os.scandir für bessere Performance bei vielen Dateien
    try:
        for entry in os.scandir(folder_selected):
            # Wir suchen nach dem String im Dateinamen
            if ":Zone.Identifier" in entry.name:
                try:
                    os.remove(entry.path)
                    print(f"Gelöscht: {entry.name}")
                    count += 1
                except Exception as e:
                    print(f"Fehler beim Löschen von {entry.name}: {e}")
    except Exception as e:
        messagebox.showerror("Fehler", f"Ordner konnte nicht gelesen werden: {e}")
        return

    # Erfolgsmeldung
    messagebox.showinfo("Fertig", f"Säuberung abgeschlossen.\n{count} Identifikatoren wurden gelöscht.")
    root.destroy()

if __name__ == "__main__":
    remove_identifiers()