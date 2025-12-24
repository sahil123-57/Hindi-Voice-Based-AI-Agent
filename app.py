from stt import speech_to_text
from tts import text_to_speech
from eligibility import find_eligible_schemes
from memory import Memory

memory = Memory()

text_to_speech("नमस्ते, मैं सरकारी योजना सहायक हूँ।")

while True:
    user_input = speech_to_text()

    if user_input is None:
        text_to_speech(
            "माफ़ कीजिए, आपकी आवाज़ साफ़ नहीं आई। कृपया धीरे और साफ़ बोलिए।"
        )
        continue

    print("User:", user_input)

    # -------- PLANNER (slot filling) --------
    if "उम्र" in user_input:
        memory.update("age", int("".join(filter(str.isdigit, user_input))))
    elif "आय" in user_input:
        memory.update("income", int("".join(filter(str.isdigit, user_input))))
    elif "महिला" in user_input:
        memory.update("gender", "Female")
    elif "पुरुष" in user_input:
        memory.update("gender", "Male")
    elif "राज्य" in user_input:
        memory.update("state", user_input.split()[-1])

    # -------- EVALUATOR --------
    if not memory.is_complete():
        text_to_speech(
            "कृपया अपनी उम्र, आय, लिंग और राज्य की जानकारी दें।"
        )
        continue

    # -------- EXECUTOR --------
    schemes = find_eligible_schemes(memory.slots)

    if schemes:
        text_to_speech(
            "आप इन योजनाओं के लिए पात्र हैं: " + " , ".join(schemes)
        )
    else:
        text_to_speech(
            "माफ़ कीजिए, आप किसी भी योजना के लिए पात्र नहीं हैं।"
        )

    break
