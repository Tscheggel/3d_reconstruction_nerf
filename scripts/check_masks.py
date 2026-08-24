from PIL import Image
import numpy as np
import os

# Pfad zu einer deiner Masken (bitte anpassen falls der Name anders ist)
mask_path = "../data/instant-ngp-masked-test/masks/frame_00001.png"

if not os.path.exists(mask_path):
    print(f"Fehler: Datei {mask_path} nicht gefunden!")
else:
    img = Image.open(mask_path)
    img_np = np.array(img)
    
    print(f"--- Analyse für: {mask_path} ---")
    print(f"Format: {img.format}")
    print(f"Modus: {img.mode}") # Sollte L (Greyscale) oder RGB sein
    print(f"Größe: {img.size}")
    print(f"Wertebereich: Min={img_np.min()}, Max={img_np.max()}")
    print(f"Durchschnittswert: {img_np.mean():.2f}")
    
    if img_np.max() == 0:
        print("ALARM: Die Maske ist komplett SCHWARZ!")
    elif img_np.max() < 128:
        print("WARNUNG: Die Maske ist sehr dunkel. Nerfstudio erkennt das evtl. als leer.")
    elif img_np.mean() > 250:
        print("WARNUNG: Die Maske ist fast komplett WEISS. Fast nichts wird maskiert.")
    else:
        print("Die Maske scheint technisch okay zu sein.")