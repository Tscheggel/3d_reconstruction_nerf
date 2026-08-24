import os
import numpy as np
import torch
import glob
from PIL import Image
import sam3
from sam3 import build_sam3_image_model
from sam3.model.sam3_image_processor import Sam3Processor
import tkinter as tk
from tkinter import filedialog, messagebox

# --------------------------------------------------
# Initialisiere Modell einmal
# --------------------------------------------------
def init_sam3_model():
    sam3_root = os.path.dirname(sam3.__file__)
    torch.backends.cuda.matmul.allow_tf32 = True
    torch.backends.cudnn.allow_tf32 = True

    bpe_path = f"{sam3_root}/assets/bpe_simple_vocab_16e6.txt.gz"
    model = build_sam3_image_model(bpe_path=bpe_path)
    processor = Sam3Processor(model, confidence_threshold=0.5)

    return model, processor

# --------------------------------------------------
# Masken-Utilities
# --------------------------------------------------
def extract_binary_mask(results, threshold=0.5):
    if len(results["scores"]) == 0:
        return None

    best_idx = torch.argmax(results["scores"]).item()
    mask = results["masks"][best_idx][0]

    # Sicherstellen, dass die Maske binär ist (0 oder 255)
    binary_mask = (mask > threshold).cpu().numpy().astype(np.uint8) * 255
    return binary_mask

def save_mask(mask_array, output_path):
    # WICHTIG: Explizit als 1-Kanal Graustufen-Bild (L) speichern
    # Wir konvertieren das numpy array erst in ein PIL Image
    mask_img = Image.fromarray(mask_array, mode="L")
    # Wir erzwingen beim Speichern, dass keine Optimierungen 
    # vorgenommen werden, die die Kanäle verändern könnten
    mask_img.save(output_path, "PNG")

# --------------------------------------------------
# Einzelnes Bild verarbeiten
# --------------------------------------------------
def process_single_frame(frame_path, processor, mask_dir):
    os.makedirs(mask_dir, exist_ok=True)

    image = Image.open(frame_path).convert("RGB")
    state = processor.set_image(image)
    processor.reset_all_prompts(state)
    state = processor.set_text_prompt(state=state, prompt="single big tree, foreground")

    mask = extract_binary_mask(state)
    if mask is None:
        print(f"No Leaves and branches found in {frame_path}")
        return

    filename = os.path.basename(frame_path)
    # Wir bleiben bei .png, da Nerfstudio PNG-Masken bevorzugt
    mask_path = os.path.join(mask_dir, os.path.splitext(filename)[0] + ".png")

    save_mask(mask, mask_path)
    print(f"Saved 1-channel mask to {mask_path}")

# --------------------------------------------------
# Ganzen Ordner verarbeiten
# --------------------------------------------------
def process_folder(images_dir, processor, masks_dir):
    os.makedirs(masks_dir, exist_ok=True)

    frame_paths = (
        glob.glob(os.path.join(images_dir, "*.jpg")) +
        glob.glob(os.path.join(images_dir, "*.png")) +
        glob.glob(os.path.join(images_dir, "*.jpeg")) + 
        glob.glob(os.path.join(images_dir, "*.JPG"))
    )

    for frame_path in sorted(frame_paths):
        process_single_frame(frame_path, processor, masks_dir)

# --------------------------------------------------
# MAIN mit UI
# --------------------------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    messagebox.showinfo("SAM3 Maskierung", "Bitte wähle den Ordner aus, der die zu maskierenden Bilder enthält.")
    input_images_dir = filedialog.askdirectory(title="Bild-Ordner auswählen")
    
    if not input_images_dir:
        print("Abbruch: Kein Eingabe-Ordner gewählt.")
        exit()

    messagebox.showinfo("Ziel wählen", "Bitte wähle den Ordner aus, in dem die Masken gespeichert werden sollen.")
    output_masks_dir = filedialog.askdirectory(title="Masken-Zielordner auswählen")

    if not output_masks_dir:
        print("Abbruch: Kein Ziel-Ordner gewählt.")
        exit()

    print("Lade SAM3 Modell... Bitte warten.")
    model, processor = init_sam3_model()

    print(f"\nStarte Maskierung: {input_images_dir} -> {output_masks_dir}")
    process_folder(input_images_dir, processor, output_masks_dir)

    messagebox.showinfo("Fertig!", f"Alle Masken wurden erfolgreich als 1-Kanal-PNGs in {output_masks_dir} gespeichert.")
    print("\nAll done.")