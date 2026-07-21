import pyttsx3
import requests
import time

settings = {
    "rate": 150,
    "volume": 0.9
}

sentences = [
    "1) Hello! I am your computer!",
    "2) Python is awesome!",
    "3) This is AI speaking!",
    "4) Welcome to the future!",
    "5) Never give up on learning!",
    "6) AI can be fun and helpful!",
    "7) Speak your thoughts into code!"
]

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty("volume", settings["volume"])
    engine.setProperty("rate", settings["rate"])
    engine.say(text)
    engine.runAndWait()

def get_joke():
    try:
        joke = requests.get("https://official-joke-api.appspot.com/random_joke").json()
        text = f"{joke['setup']} ... ... {joke['punchline']}"
        speak(text)
    except Exception:
        speak("I couldn't grab a joke right now. Please check your internet connection.")

def set_rate(rate=150):
    settings["rate"] = rate

def set_volume(volume=0.9):
    settings["volume"] = volume

def main():
    set_rate(150)
    set_volume(0.9)
    while True:
        command = input("\nHello! What would you like me to do today:\n1) Tell a joke\n2) Say something\n3) Change volume\n4) Change speech rate\n5) exit\n(enter the number only)\n>>> ")
        
        if "1" in command or "one" in command.lower():
            get_joke()
        
        elif "2" in command or "two" in command.lower():
            print("\nType 1 if you would like to choose what you would like me to speak or type 2 to choose from the list below (just type in the number)\n>>> ")  
            print('\n'.join(sentences))
            choice = input()
            if "1" in choice:
                text = input("Enter the text you would like me to say\n>>> ")
            elif "2" in choice:
                try:
                    num = int(input("Enter the number of the sentence in the list you would like me to speak (1-7)\n>>> "))
                    text = sentences[num-1] 
                except (ValueError, IndexError):
                    speak("That is not a valid number in the list.")
                    continue

            speak(text)

        elif "3" in command or "three" in command.lower():
            try:
                volume = float(input("Enter the new volume (0.0 to 1.0, default is 0.9): "))
                set_volume(volume)
            except ValueError:
                speak("Invalid number.")

        elif "4" in command or "four" in command.lower():
            try:
                rate = int(input("Enter the new speech rate (default is 150): "))
                set_rate(rate)
            except ValueError:
                speak("Invalid number.")

        elif "5" in command or "exit" in command.lower():
            speak("goodbye")
            break

        else:
            speak("Invalid input. Please try again")
    
if __name__ == "__main__":
    main()
