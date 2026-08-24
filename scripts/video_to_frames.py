import os
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog

def video_to_frames_hq():
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    # 1. Video-Datei auswählen
    video_path = filedialog.askopenfilename(
        title="Video-Datei wählen", 
        filetypes=[
                    ("Video files", "*.mp4 *.MP4 *.mov *.MOV *.avi *.mkv"),
                    ("All files", "*.*")
                ]    
    )
    if not video_path: return

    # 2. Ausgabe-Ordner wählen
    output_folder = filedialog.askdirectory(title="Ausgabe-Ordner für Frames wählen")
    if not output_folder: return

    # 3. FPS abfragen
    fps = simpledialog.askfloat("FPS", "Bilder pro Sekunde (z.B. 2, 5 oder 15):", initialvalue=5.0)
    if fps is None: fps = 5.0

    # 4. Format-Wahl (PNG für verlustfrei, JPG für Speicherplatz)
    # Ich setze hier standardmäßig auf PNG für die beste NeRF-Qualität
    use_png = messagebox.askyesno("Format wählen", "Möchtest du verlustfreie PNGs nutzen?\n(Ja = Beste Qualität / Nein = Hochwertige JPEGs)")

    os.makedirs(output_folder, exist_ok=True)

    if use_png:
        output_template = os.path.join(output_folder, "frame_%05d.png")
        # PNG braucht keine speziellen Qualitäts-Flags, da es standardmäßig verlustfrei ist
        cmd = ["ffmpeg", "-i", video_path, "-vf", f"fps={fps}", "-sws_flags", "lanczos", output_template]
    else:
        output_template = os.path.join(output_folder, "frame_%05d.jpg")
        # -qscale:v 1 erzwingt die absolut höchste JPEG-Qualität
        cmd = ["ffmpeg", "-i", video_path, "-vf", f"fps={fps}", "-qscale:v", "1", "-qmin", "1", "-sws_flags", "lanczos", output_template]

    print(f"\n--- Starte HQ-Extraktion ({'PNG' if use_png else 'JPG'}) ---")
    
    try:
        subprocess.run(cmd, check=True)
        messagebox.showinfo("Fertig!", f"Frames wurden verlustfrei gespeichert in:\n{output_folder}")
    except Exception as e:
        messagebox.showerror("Fehler", f"Fehler: {e}")

if __name__ == "__main__":
    video_to_frames_hq()