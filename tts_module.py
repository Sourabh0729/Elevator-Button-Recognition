# ===============================
# Text to Speech Module
# Speaks out detected text
# ===============================

import pyttsx3

def speak_text(text):
    if text.strip() == "":
        print("No text detected to speak.")
        return
    
    engine = pyttsx3.init()
    engine.say("Detected buttons are " + text)
    engine.runAndWait()