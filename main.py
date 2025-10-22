# =========================================
# Elevator Button Recognition System
# Processes multiple elevator images
# Mini Project by: Sourabh Gajbe (CSE)
# =========================================

import os
from ocr_module import detect_text
from tts_module import speak_text

# Folder containing all elevator images
image_folder = "images"

# List all image files in the folder
image_files = [f for f in os.listdir(image_folder) if f.endswith(('.jpg', '.png', '.jpeg'))]

# Loop through all images
for img_name in image_files:
    print("\n=========================================")
    print("Processing Image:", img_name)
    print("=========================================")
    
    image_path = os.path.join(image_folder, img_name)
    
    # Step 1: Detect text from current image
    text = detect_text(image_path)
    
    # Step 2: Print detected text
    print("Detected Buttons are:\n", text)
    
    # Step 3: Speak the text
    speak_text(text)