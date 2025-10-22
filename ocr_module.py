# ===============================
# OCR Module
# Detects text from elevator image
# ===============================

import cv2
import pytesseract

def detect_text(image_path):
    # Path to tesseract executable
    pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

    # Load the image
    img = cv2.imread(image_path)
    if img is None:
        print("Error: Image not found.")
        return ""

    # Convert image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Apply thresholding for better OCR
    _, thresh = cv2.threshold(gray, 120, 255, cv2.THRESH_BINARY)

    # Extract text
    text = pytesseract.image_to_string(thresh)

    # Show processed image
    cv2.imshow("Processed Image", thresh)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return text