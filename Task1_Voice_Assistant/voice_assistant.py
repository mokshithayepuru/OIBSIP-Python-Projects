import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser


# Text to Speech setup
engine = pyttsx3.init()

engine.setProperty("rate", 150)


def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()



def listen():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)

        audio = recognizer.listen(source)


    try:
        command = recognizer.recognize_google(audio)

        print("You:", command)

        return command.lower()


    except sr.UnknownValueError:

        speak("Sorry, I did not understand. Please repeat.")
        return ""


    except sr.RequestError:

        speak("Speech service is unavailable.")
        return ""



def tell_time():

    current_time = datetime.datetime.now().strftime("%I:%M %p")

    speak(f"The current time is {current_time}")



def tell_date():

    today = datetime.datetime.now().strftime("%d %B %Y")

    speak(f"Today's date is {today}")



def search_web(query):

    speak("Searching the web")

    url = "https://www.google.com/search?q=" + query

    webbrowser.open(url)



# Main Program

speak("Hello, I am your voice assistant. How can I help you?")


while True:

    command = listen()


    if "hello" in command:

        speak("Hello, nice to meet you")


    elif "time" in command:

        tell_time()


    elif "date" in command:

        tell_date()


    elif "search" in command:

        query = command.replace("search", "")

        search_web(query)


    elif "exit" in command or "stop" in command:

        speak("Goodbye")

        break


    elif command:

        speak("I don't know that command yet.")