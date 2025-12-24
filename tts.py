from gtts import gTTS
import os
import uuid

def text_to_speech(text):
    print("Agent:", text)
    filename = f"response_{uuid.uuid4()}.mp3"
    tts = gTTS(text=text, lang="hi")
    tts.save(filename)
    os.system(f"start {filename}")  # Windows
