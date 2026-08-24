import json
import os

# Pfad zu deiner transforms.json
file_path = "../nerfstudio_input/transforms.json"

with open(file_path, "r") as f:
    data = json.load(f)

count = 0
for frame in data.get("frames", []):
    # Wir nehmen den Basisnamen vom Bildpfad (z.B. frame_00001)
    # Das ist sicherer, als sich auf einen existierenden mask_path zu verlassen
    base_name = os.path.basename(frame["file_path"]).split('.')[0]
    
    # Korrektur/Zuweisung des Maskenpfads:
    # Egal ob das Feld fehlt oder eine falsche Endung (.jpg) hat,
    # es wird hier auf den korrekten Stand (.png) gebracht.
    frame["mask_path"] = f"masks/{base_name}.png"
    
    count += 1

with open(file_path, "w") as f:
    json.dump(data, f, indent=4)

print(f"Korrektur abgeschlossen: {count} Frames wurden aktualisiert.")
print("Alle Maskenpfade zeigen nun einheitlich auf 'masks/*.png'.")