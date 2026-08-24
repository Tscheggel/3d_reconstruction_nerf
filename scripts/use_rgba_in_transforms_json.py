import json
import os

def patch_for_rgba(json_path="instant-ngp-masked-test/transforms.json", new_image_dir="images_rgba"):
    with open(json_path, "r") as f:
        data = json.load(f)

    # Wichtig für RGBA-Support
    data["has_masks"] = False  # Wir brauchen die separaten Masken-Pfade nicht mehr
    
    count = 0
    for frame in data["frames"]:
        # Hol den reinen Dateinamen (z.B. frame_00001.png)
        original_path = frame["file_path"]
        file_name = os.path.basename(original_path)
        
        # Falls das Original ein .jpg war, das Script oben es aber als .png gespeichert hat:
        file_name_png = os.path.splitext(file_name)[0] + ".png"
        
        # Pfad auf den neuen RGBA-Ordner umbiegen
        frame["file_path"] = os.path.join(new_image_dir, file_name_png)
        
        # Wir entfernen den mask_path, damit Nerfstudio sich voll auf den Alpha-Kanal verlässt
        if "mask_path" in frame:
            del frame["mask_path"]
        
        count += 1

    with open(json_path, "w") as f:
        json.dump(data, f, indent=4)
    
    print(f"Erfolg! {count} Frames auf {new_image_dir} umgestellt und für RGBA vorbereitet.")

if __name__ == "__main__":
    patch_for_rgba()