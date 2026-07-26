import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# Initialize text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

recognizer = sr.Recognizer()

while True:
    try:
        with sr.Microphone() as source:
            print("\nListening...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source)

        command = recognizer.recognize_google(audio).lower()
        print("You said:", command)

        if "hello" in command:
            speak("Hello! How can I help you?")

        elif "time" in command:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The current time is {current_time}")

        elif "date" in command:
            current_date = datetime.datetime.now().strftime("%d %B %Y")
            speak(f"Today's date is {current_date}")

        elif "search" in command:
            speak("What should I search for?")
            with sr.Microphone() as source:
                audio = recognizer.listen(source)
            query = recognizer.recognize_google(audio)
            webbrowser.open(f"https://www.google.com/search?q={query}")
            speak(f"Searching for {query}")

        elif "exit" in command or "stop" in command:
            speak("Goodbye!")
            break

        else:
            speak("Sorry, I didn't understand that command.")

    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that. Please repeat.")

    except Exception as e:
        print("Error:", e)
        speak("An error occurred.")