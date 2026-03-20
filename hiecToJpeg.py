import os
from tkinter import Tk, filedialog
from PIL import Image
import pillow_heif

# Enable HEIC support
pillow_heif.register_heif_opener()

def convert_heic_to_jpg(input_path):
    output_path = os.path.splitext(input_path)[0] + ".jpg"
    
    try:
        image = Image.open(input_path)
        image.convert("RGB").save(output_path, "JPEG", quality=90)
        
        # Delete original HEIC file
        os.remove(input_path)

        print(f"Converted & deleted: {input_path}")
    
    except Exception as e:
        print(f"Error: {input_path} -> {e}")

def select_folder():
    root = Tk()
    root.withdraw()  # Hide main window
    
    folder = filedialog.askdirectory(title="Select Folder")
    return folder

def process_folder(folder):
    for root_dir, _, files in os.walk(folder):
        for file in files:
            if file.lower().endswith(".heic"):
                input_path = os.path.join(root_dir, file)
                convert_heic_to_jpg(input_path)

if __name__ == "__main__":
    folder = select_folder()

    if not folder:
        print("No folder selected.")
    else:
        process_folder(folder)
        print("Done!")