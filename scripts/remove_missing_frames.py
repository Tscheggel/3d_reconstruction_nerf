import json
import os
import tkinter as tk
from tkinter import filedialog, messagebox
from collections import OrderedDict

def remove_missing_frames_only():
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    # 1. Pfade abfragen
    messagebox.showinfo("Schritt 1", "Wähle die transforms.json aus.")
    json_path = filedialog.askopenfilename(title="transforms.json wählen", filetypes=[("JSON files", "*.json")])
    if not json_path: return

    messagebox.showinfo("Schritt 2", "Wähle den Bilder-Ordner zum Abgleich (z.B. images_rgba).")
    image_dir = filedialog.askdirectory(title="Bild-Ordner wählen")
    if not image_dir: return

    # 2. Inventar des Ordners erstellen (wir prüfen auf Basis des reinen Dateinamens)
    existing_filenames = set(os.listdir(image_dir))

    # 3. JSON laden
    try:
        with open(json_path, 'r') as f:
            data = json.load(f, object_pairs_hook=OrderedDict)
    except Exception as e:
        messagebox.showerror("Fehler", f"Konnte JSON nicht lesen: {e}")
        return

    original_count = len(data["frames"])
    new_frames = []
    removed_count = 0

    # 4. Frames filtern
    for frame in data["frames"]:
        # Wir extrahieren den Dateinamen aus dem vorhandenen Pfad in der JSON
        # z.B. aus "images/frame_001.png" wird "frame_001.png"
        img_name_in_json = os.path.basename(frame["file_path"])

        # Check: Existiert exakt dieser Dateiname im gewählten Ordner?
        if img_name_in_json in existing_filenames:
            new_frames.append(frame) # Frame bleibt exakt so wie er ist
        else:
            removed_count += 1
            print(f"Lösche Frame aus JSON: {img_name_in_json} (nicht im Ordner gefunden)")

    # 5. Speichern
    data["frames"] = new_frames
    
    try:
        with open(json_path, 'w') as f:
            json.dump(data, f, indent=4)
        
        messagebox.showinfo("Erfolg", 
                            f"Bereinigung abgeschlossen!\n\n"
                            f"Ursprüngliche Frames: {original_count}\n"
                            f"Behalten: {len(new_frames)}\n"
                            f"Gelöscht: {removed_count}\n\n"
                            f"Pfade wurden NICHT verändert.")
    except Exception as e:
        messagebox.showerror("Fehler", f"Fehler beim Speichern: {e}")

    root.destroy()

if __name__ == "__main__":
    remove_missing_frames_only()