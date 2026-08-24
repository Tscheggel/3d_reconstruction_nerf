from PIL import Image
from pathlib import Path

# Pfad zu deinem Masken-Ordner
mask_folder = Path("data/processed_data/masks")

# Alle .jpg-Dateien im Masken-Ordner durchsuchen
for jpg_path in mask_folder.rglob("*.jpg"):
    # Bild öffnen
    img = Image.open(jpg_path)
    
    # Speichern als PNG mit gleichem Namen
    png_path = jpg_path.with_suffix(".png")
    img.save(png_path)
    print(f"Konvertiert: {jpg_path} → {png_path}")
    
    # Original .jpg löschen
    jpg_path.unlink()
    print(f"Gelöscht: {jpg_path}")

print("Alle Masken wurden erfolgreich konvertiert und die JPG-Dateien gelöscht!")
