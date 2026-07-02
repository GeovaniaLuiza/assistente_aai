import pyttsx3

def falar(texto):
    if not texto:
        return

    engine = pyttsx3.init()   # 🔥 novo engine sempre
    engine.setProperty("rate", 170)

    engine.say(str(texto))
    engine.runAndWait()
    engine.stop()