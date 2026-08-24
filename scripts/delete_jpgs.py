from pathlib import Path

# Pfad zu deinem Masken-Ordner
mask_folder = Path("processed_data/masks")

# Alle .jpg-Dateien im Masken-Ordner (inkl. Unterordner) durchsuchen und löschen
for jpg_path in mask_folder.rglob("*.jpg"):
    jpg_path.unlink()
    print(f"Gelöscht: {jpg_path}")

print("Alle JPG-Dateien wurden gelöscht!")
