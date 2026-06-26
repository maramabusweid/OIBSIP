import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def greet():
    speak("Hello, I am your voice assistant")

def tell_time():
    time = datetime.datetime.now().strftime("%H:%M")
    speak("The time is " + time)

def tell_date():
    date = datetime.datetime.now().strftime("%Y-%m-%d")
    speak("Today's date is " + date)

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print("You said:", command)
    except:
        speak("Sorry, I did not understand")
        return ""

    return command.lower()

greet()

while True:
    command = take_command()

    if "hello" in command:
        speak("Hello there!")

    elif "time" in command:
        tell_time()

    elif "date" in command:
        tell_date()

    elif "search" in command:
        speak("What should I search?")
        query = take_command()
        webbrowser.open("https://www.google.com/search?q=" + query)

    elif "exit" in command:
        speak("Goodbye")
        break
