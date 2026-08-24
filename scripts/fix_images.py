import cv2
import os

# PFAD ANPASSEN: Zeige auf den images-Ordner in deinem Trainingsverzeichnis
image_folder = "../data/instant-ngp-masked-test/images"

print("Konvertiere Bilder zu reinem RGB (3 Kanäle)...")
for filename in os.listdir(image_folder):
    if filename.endswith(".png"):
        path = os.path.join(image_folder, filename)
        img = cv2.imread(path) # imread lädt standardmäßig 3 Kanäle (BGR)
        if img is not None:
            # Wir speichern es explizit ohne Alpha-Kanal
            cv2.imwrite(path, img)

print("Fertig! Deine Bilder sind jetzt bereit für Nerfstudio.")