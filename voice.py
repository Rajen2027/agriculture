import speech_recognition as sr

def speech_to_text():

    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:

            recognizer.adjust_for_ambient_noise(source)

            audio = recognizer.listen(source)

        text = recognizer.recognize_google(
            audio,
            language="bn-IN"
        )

        return text

    except:
        return ""