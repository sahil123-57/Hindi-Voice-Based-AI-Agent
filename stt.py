import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
import uuid
import os
import time

def speech_to_text():
    fs = 16000
    duration = 8  # seconds

    print("\n🎤 कृपया अभी बोलना शुरू करें (8 सेकंड)...")
    time.sleep(1)

    try:
        recording = sd.rec(
            int(duration * fs),
            samplerate=fs,
            channels=1,
            dtype="int16"
        )
        sd.wait()
    except Exception as e:
        print("Microphone error:", e)
        return None

    filename = f"input_{uuid.uuid4()}.wav"
    wav.write(filename, fs, recording)

    recognizer = sr.Recognizer()

    try:
        with sr.AudioFile(filename) as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.record(source)

        text = recognizer.recognize_google(audio, language="hi-IN")
        print("User said:", text)
        return text

    except sr.UnknownValueError:
        return None
    except sr.RequestError:
        return None
    finally:
        if os.path.exists(filename):
            os.remove(filename)
