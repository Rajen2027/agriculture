import asyncio
import edge_tts
import os

OUTPUT_FILE = "output.mp3"
VOICE = "en-US-AriaNeural"


async def generate_voice(text):
    communicate = edge_tts.Communicate(
        text=str(text),
        voice=VOICE
    )
    await communicate.save(OUTPUT_FILE)


def speak(text):
    try:
        print("========== SPEAKER ==========")
        print("Speak Started")

        if os.path.exists(OUTPUT_FILE):
            os.remove(OUTPUT_FILE)

        asyncio.run(generate_voice(text))

        if os.path.exists(OUTPUT_FILE):
            print("Voice Saved Successfully")
            return True
        else:
            print("output.mp3 not created")
            return False

    except Exception as e:
        print("Speak Error:", e)
        return False


if __name__ == "__main__":
    success = speak("Hello, this is a test.")

    if success:
        print("Test Successful")
    else:
        print("Test Failed")