import os
import tkinter as tk
from tkinter import filedialog, messagebox

def sync_images_to_masks():
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    # 1. Ordner abfragen
    image_dir = filedialog.askdirectory(title="Wähle den ORDNER MIT BILDERN (die gefiltert werden sollen)")
    if not image_dir: return
    
    mask_dir = filedialog.askdirectory(title="Wähle den ORDNER MIT MASKEN")
    if not mask_dir: return

    # 2. Dateilisten erstellen (ohne Endung für den Vergleich)
    # Wir schauen nach .png, .jpg, .jpeg
    image_files = [f for f in os.listdir(image_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    mask_names = {os.path.splitext(f)[0] for f in os.listdir(mask_dir) if f.lower().endswith('.png')}

    deleted_count = 0
    keep_count = 0

    # 3. Vergleich und Löschen
    print(f"Prüfe {len(image_files)} Bilder gegen {len(mask_names)} Masken...")

    for img_file in image_files:
        img_name_no_ext = os.path.splitext(img_file)[0]
        
        if img_name_no_ext not in mask_names:
            # Keine Maske gefunden -> Bild löschen
            img_path = os.path.join(image_dir, img_file)
            try:
                os.remove(img_path)
                print(f"Gelöscht (keine Maske): {img_file}")
                deleted_count += 1
            except Exception as e:
                print(f"Fehler beim Löschen von {img_file}: {e}")
        else:
            keep_count += 1

    # 4. Abschlussmeldung
    messagebox.showinfo("Synchronisation fertig", 
                        f"Bereinigung abgeschlossen!\n\n"
                        f"Behalten: {keep_count} Bilder\n"
                        f"Gelöscht: {deleted_count} Bilder ohne Maske.")
    root.destroy()

if __name__ == "__main__":
    sync_images_to_masks()