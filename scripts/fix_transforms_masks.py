import json
import os
import tkinter as tk
from tkinter import filedialog, messagebox
from collections import OrderedDict

def fix_json_masks():
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    # 1. Dateien und Ordner abfragen
    json_path = filedialog.askopenfilename(
        title="Wähle die transforms.json aus",
        filetypes=[("JSON files", "*.json")]
    )
    if not json_path:
        return

    masks_folder = filedialog.askdirectory(title="Wähle den ORDNER aus, in dem die Masken liegen")
    if not masks_folder:
        return

    # 2. JSON laden
    try:
        with open(json_path, 'r') as f:
            # OrderedDict verwenden, um die Reihenfolge der Keys beizubehalten
            data = json.load(f, object_pairs_hook=OrderedDict)
    except Exception as e:
        messagebox.showerror("Fehler", f"Konnte JSON nicht lesen: {e}")
        return

    if "frames" not in data:
        messagebox.showerror("Fehler", "Keine 'frames' in der JSON gefunden!")
        return

    original_count = len(data["frames"])
    valid_frames = []
    removed_count = 0

    print(f"Prüfe {original_count} Frames...")

    # 3. Frames filtern
    for frame in data["frames"]:
        # Wir extrahieren den Dateinamen aus dem mask_path (z.B. "masks/frame_00347.png")
        mask_path_in_json = frame.get("mask_path", "")
        if not mask_path_in_json:
            print(f"Frame {frame.get('file_path')} hat keinen mask_path Eintrag. Entferne...")
            removed_count += 1
            continue
            
        mask_filename = os.path.basename(mask_path_in_json)
        full_mask_path = os.path.join(masks_folder, mask_filename)

        # Prüfen, ob die Datei im masks-Ordner existiert
        if os.path.exists(full_mask_path):
            valid_frames.append(frame)
        else:
            print(f"Maske nicht gefunden: {mask_filename} -> Frame entfernt.")
            removed_count += 1

    # 4. JSON aktualisieren
    data["frames"] = valid_frames
    
    # Sicherstellen, dass has_masks auf True steht, wenn noch Frames übrig sind
    if len(valid_frames) > 0:
        data["has_masks"] = True

    # 5. Speichern
    try:
        # Backup erstellen
        backup_path = json_path + ".bak"
        with open(backup_path, 'w') as f:
            json.dump(data, f, indent=4)
            
        # Original überschreiben
        with open(json_path, 'w') as f:
            json.dump(data, f, indent=4)
            
        messagebox.showinfo("Erfolg", 
                            f"Bereinigung abgeschlossen!\n\n"
                            f"Ursprüngliche Frames: {original_count}\n"
                            f"Gültige Frames: {len(valid_frames)}\n"
                            f"Entfernte Frames: {removed_count}\n\n"
                            f"Ein Backup wurde als .bak gespeichert.")
    except Exception as e:
        messagebox.showerror("Fehler", f"Konnte JSON nicht speichern: {e}")

if __name__ == "__main__":
    fix_json_masks()