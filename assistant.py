import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes

listener = sr.Recognizer()

# Initialize Speech Engine
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # female
engine.setProperty('rate', 170)

def talk(text):
    print("🤖:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    try:
        with sr.Microphone() as source:
            listener.adjust_for_ambient_noise(source, duration=0.8)
            print("🎙 Listening...")
            audio = listener.listen(source, timeout=6, phrase_time_limit=6)
            command = listener.recognize_google(audio, language="en-in")
            print("✅ You said:", command)
            return command.lower()
    except:
        talk("Sorry, I couldn't hear that. Say again.")
        return ""

def run_jarvis():
    command = listen()

    if command == "":
        return

    if "hi" in command or "hello" in command:
        talk("Hello! How are you?")

    elif "assalam" in command:
        talk("Wa alaikum assalam")

    elif "how are you" in command:
        talk("Alhamdulillah, I am fine. How are you?")

    elif "play" in command:
        song = command.replace("play", "")
        talk("Playing " + song)
        pywhatkit.playonyt(song)

    elif "time" in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        talk("The time is " + time)

    elif "who is" in command:
        person = command.replace("who is", "")
        info = wikipedia.summary(person, 1)
        talk(info)

    elif "joke" in command:
        talk(pyjokes.get_joke())

    elif "stop" in command or "bye" in command:
        talk("Goodbye! Take care.")
        exit()

    else:
        talk("I heard you, but I am still learning that command.")

while True:
    run_jarvis()
