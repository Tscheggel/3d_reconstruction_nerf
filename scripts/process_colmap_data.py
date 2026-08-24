import cv2
import numpy as np
import os
import json
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox
import time
from collections import OrderedDict

def process_data_with_colmap_import():
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    # 1. Pfade abfragen
    image_folder = filedialog.askdirectory(title="1. Original-Bilder wählen")
    if not image_folder: return
    colmap_dir = filedialog.askdirectory(title="3. COLMAP sparse/0 Ordner wählen")
    if not colmap_dir: return
    output_root_dir = filedialog.askdirectory(title="4. ZIEL-ORDNER wählen")
    if not output_root_dir: return

    # 2. Nerfstudio Import
    print("--- Starte Nerfstudio Import ---")
    import_cmd = (
        f'ns-process-data images '
        f'--data "{image_folder}" '
        f'--output-dir "{output_root_dir}" '
        f'--colmap-model-path "{colmap_dir}" '
        f'--skip-colmap'
    )

    try:
        subprocess.run(import_cmd, shell=True, check=True)
    except Exception as e:
        messagebox.showerror("Fehler", f"ns-process-data fehlgeschlagen: {e}")
        return

    # Pfade definieren
    generated_json = os.path.join(output_root_dir, "transforms.json")
    output_images_folder = os.path.join(output_root_dir, "images")

    print("Warte kurz auf das Dateisystem...")
    time.sleep(2) 

if __name__ == "__main__":
    process_data_with_colmap_import()