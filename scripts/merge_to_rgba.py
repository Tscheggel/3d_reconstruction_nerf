import os
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
from tqdm import tqdm

def process_rgba():
    # 1. GUI Fenster initialisieren und verstecken
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    # 2. Pfade vom User abfragen
    image_dir = filedialog.askdirectory(title="1. Ordner mit ORIGINAL-BILDERN wählen")
    if not image_dir: return
    
    mask_dir = filedialog.askdirectory(title="2. Ordner mit MASKEN wählen")
    if not mask_dir: return
    
    output_dir = filedialog.askdirectory(title="3. ZIEL-ORDNER für RGBA-Bilder wählen")
    if not output_dir: return

    # 3. Verarbeitung
    file_list = [f for f in os.listdir(image_dir) if f.lower().endswith((".png", ".jpg", ".jpeg"))]
    count = 0

    print(f"Starte Konvertierung von {len(file_list)} Bildern...")

    for filename in tqdm(file_list):
        img_path = os.path.join(image_dir, filename)
        
        # Flexibler Masken-Check (ersetzt .jpg/.jpeg durch .png für die Maske)
        name_no_ext = os.path.splitext(filename)[0]
        mask_path = os.path.join(mask_dir, name_no_ext + ".png")
        
        if os.path.exists(mask_path):
            try:
                img = Image.open(img_path).convert("RGB")
                mask = Image.open(mask_path).convert("L")
                
                # Prüfen, ob Größen übereinstimmen, sonst skalieren
                if img.size != mask.size:
                    mask = mask.resize(img.size, Image.NEAREST)
                
                # Maske als Alpha-Kanal einfügen
                img.putalpha(mask)
                
                # Als PNG speichern (erzwingt .png wegen Alpha-Kanal)
                out_path = os.path.join(output_dir, name_no_ext + ".png")
                img.save(out_path)
                count += 1
            except Exception as e:
                print(f"Fehler bei {filename}: {e}")
        else:
            # Optional: Warnung, wenn zu einem Bild keine Maske gefunden wurde
            print(f"Übersprungen: Keine Maske für {filename} gefunden.")

    # 4. Abschlussmeldung
    messagebox.showinfo("Erfolg", f"Fertig!\n{count} RGBA-Bilder wurden erstellt.\nSpeicherort: {output_dir}")
    root.destroy()

if __name__ == "__main__":
    process_rgba()