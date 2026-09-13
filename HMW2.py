import speech_recognition as sr
import pyttsx3
import time
import random

facts = [
    "Women blink nearly twice as much as men.",
    "Salt used to be a currency.",
    "In 10 minutes, a hurricane releases more energy than all the world’s nuclear weapons combined.",
    "Sloths can hold their breath for longer than dolphins.",
    "A dragonfly has a lifespan of only 24 hours."
]
i = 0

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty("rate", 150)
    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[i % 2].id)

    engine.say(text)
    engine.runAndWait()

def record():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        print(f"You: {text}")
        return text.lower()
    except sr.UnknownValueError:
        print("Could not understand audio.")
    except sr.RequestError as e:
        print(f"API Error: {e}")
    return ""

def functions(text, name):
    global i
    if "hello" in text or "hi" in text:
        speak(f"Hello {name}")
        print(f"AI: Hello {name}")

    if "date" in text:
        speak(f"The date is {time.strftime('%A, %B %d, %Y')}")
        print(f"AI: The date is {time.strftime('%A, %B %d, %Y')}")

    elif "fact" in text:
        speak(f"Did you know: {random.choice(facts)}")
        print(f"AI: Did you know: {random.choice(facts)}")

    elif "voice" in text:
        i += 1
        speak("Voice has been changed.")
        print("AI: Voice has been changed.")

    elif "exit" in text or "end" in text:
        return True

    return False

def main():
    print("Audio Transcript\n")
    while True:
        speak("Please type your name.")
        print("AI: Please type your name.")
        name = input()
        if name:
            break

    speak(f"Hello {name}")
    print(f"AI: Hello {name}")

    while True:
        speak("You can: ask for the date, a fact, change the voice, or exit.")
        print("AI: You can: ask for the date, a fact, change the voice, or exit.")
        audio = record()
        if functions(audio, name):
            break

if __name__ == "__main__":
    main()