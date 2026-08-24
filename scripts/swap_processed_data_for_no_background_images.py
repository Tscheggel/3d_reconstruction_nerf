import os
import shutil

# --------------------------------------------------
# Pfade (relativ zu data/)
# --------------------------------------------------
processed_data_dir = "processed_data"
no_bg_dir          = "images_no_background"
backup_dir         = "processed_data_backup"

# --------------------------------------------------
# images*-Ordner finden
# --------------------------------------------------
image_dirs = [
    d for d in os.listdir(no_bg_dir)
    if os.path.isdir(os.path.join(no_bg_dir, d))
    and d.startswith("images")
]

def sort_key(name):
    if name == "images":
        return 0
    return int(name.split("_")[1])

# --------------------------------------------------
# Backup einmalig erstellen
# --------------------------------------------------
if not os.path.exists(backup_dir):
    print("Erstelle Backup von processed_data …")
    shutil.copytree(processed_data_dir, backup_dir)
    print(f"Backup gespeichert in: {backup_dir}")
else:
    print("Backup existiert bereits – überspringe Backup")

# --------------------------------------------------
# Ersetzen der Bilder
# --------------------------------------------------
for img_dir in sorted(image_dirs, key=sort_key):
    src_dir = os.path.join(no_bg_dir, img_dir)
    dst_dir = os.path.join(processed_data_dir, img_dir)

    if not os.path.exists(dst_dir):
        print(f"Zielordner fehlt: {dst_dir}, überspringe…")
        continue

    print(f"\nErsetze Bilder in: {dst_dir}")

    for filename in os.listdir(src_dir):
        src_file = os.path.join(src_dir, filename)
        dst_file = os.path.join(dst_dir, filename)

        if not os.path.isfile(src_file):
            continue

        if not os.path.exists(dst_file):
            print(f"Original fehlt: {filename}, überspringe…")
            continue

        # 🔁 Ersetzen
        shutil.copy2(src_file, dst_file)
        print(f"✔ ersetzt: {img_dir}/{filename}")

print("\n✅ Fertig! processed_data enthält jetzt Bilder ohne Hintergrund.")
