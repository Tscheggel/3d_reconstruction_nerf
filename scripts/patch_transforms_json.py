import json
import os
import tkinter as tk
from tkinter import filedialog, messagebox
from collections import OrderedDict

def sync_and_restructure_json():
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    # 1. Pfade abfragen
    json_path = filedialog.askopenfilename(title="Wähle die transforms.json")
    if not json_path: return
    image_dir = filedialog.askdirectory(title="Wähle den ORDNER mit den BILDERN")
    if not image_dir: return
    mask_dir = filedialog.askdirectory(title="Wähle den ORDNER mit den MASKEN")
    if not mask_dir: return

    # 2. Inventur der Ordner (Wir speichern nur die Namen ohne Endung)
    # So ist es egal, ob da .jpg, .png oder .JPG steht.
    existing_images = {os.path.splitext(f)[0]: f for f in os.listdir(image_dir) if not f.startswith('.')}
    existing_masks = {os.path.splitext(f)[0]: f for f in os.listdir(mask_dir) if not f.startswith('.')}

    # 3. JSON laden
    with open(json_path, 'r') as f:
        data = json.load(f, object_pairs_hook=OrderedDict)

    if "mask_path" in data: del data["mask_path"]
    data["has_masks"] = True
    
    original_count = len(data["frames"])
    new_frames = []

    # 4. Frames abgleichen
    for frame in data["frames"]:
        # Hol den reinen Namen aus der JSON (egal wie der Pfad dort aussieht)
        base_name = os.path.splitext(os.path.basename(frame["file_path"]))[0]

        # Check: Existiert dieser Name in beiden Ordnern?
        if base_name in existing_images and base_name in existing_masks:
            new_frame = OrderedDict()
            
            # Wir nehmen die echten Dateinamen aus den Ordnern für die JSON
            real_img_file = existing_images[base_name]
            real_mask_file = existing_masks[base_name]
            
            new_frame["file_path"] = f"images/{real_img_file}"
            new_frame["mask_path"] = f"masks/{real_mask_file}"
            
            # Restliche Daten (Matrix etc.) kopieren
            for key, value in frame.items():
                if key not in ["file_path", "mask_path"]:
                    new_frame[key] = value
            
            new_frames.append(new_frame)
        else:
            print(f"Überspringe {base_name}: Bild da? {base_name in existing_images}, Maske da? {base_name in existing_masks}")

    # 5. Speichern
    data["frames"] = new_frames
    with open(json_path, 'w') as f:
        json.dump(data, f, indent=4)

    messagebox.showinfo("Fertig", f"Frames vorher: {original_count}\nFrames nachher: {len(new_frames)}")
    root.destroy()

if __name__ == "__main__":
    sync_and_restructure_json()