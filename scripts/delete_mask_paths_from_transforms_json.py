import json
import tkinter as tk
from tkinter import filedialog, messagebox
from collections import OrderedDict

def remove_mask_paths():
    # 1. GUI für Dateiauswahl
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    json_path = filedialog.askopenfilename(
        title="Wähle die transforms.json aus",
        filetypes=[("JSON files", "*.json")]
    )

    if not json_path:
        print("Abgebrochen.")
        return

    # 2. JSON laden
    try:
        with open(json_path, 'r') as f:
            data = json.load(f, object_pairs_hook=OrderedDict)
    except Exception as e:
        messagebox.showerror("Fehler", f"Konnte Datei nicht lesen: {e}")
        return

    # 3. Masken-Einträge entfernen
    # Globalen Header-Eintrag löschen
    if "has_masks" in data:
        data["has_masks"] = False
    if "mask_path" in data:
        del data["mask_path"]

    # Einträge in jedem einzelnen Frame löschen
    count = 0
    if "frames" in data:
        for frame in data["frames"]:
            if "mask_path" in frame:
                del frame["mask_path"]
                count += 1

    # 4. Speichern
    try:
        with open(json_path, 'w') as f:
            json.dump(data, f, indent=4)
        
        messagebox.showinfo("Erfolg", f"Bereinigung abgeschlossen!\n{count} Maskenpfade wurden entfernt.")
        print(f"Fertig! {count} Pfade aus {json_path} gelöscht.")
    except Exception as e:
        messagebox.showerror("Fehler", f"Fehler beim Speichern: {e}")

    root.destroy()

if __name__ == "__main__":
    remove_mask_paths()