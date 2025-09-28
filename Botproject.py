import pyttsx3  # Text to Speech
import speech_recognition as sr  # Speech to Text
import webbrowser
import datetime
import pyjokes


# Convert speech to text
def sptxt():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening....")
        recognizer.adjust_for_ambient_noise(source)  # reduce background noise
        audio = recognizer.listen(source)
        try:
            print("Recognizing...")
            data = recognizer.recognize_google(audio)
            print(f"You said: {data}")
            return data
        except sr.UnknownValueError:
            print("Could not understand, please try again.")
            return ""  # 👈 Avoids NoneType error


# Convert text to speech
def speechtx(x):
    engine = pyttsx3.init()
    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[1].id)  # 0 = Male, 1 = Female
    engine.setProperty('rate', 150)  # speed of voice
    engine.say(x)
    engine.runAndWait()


if __name__ == '__main__':
    speechtx("Hello! I am Tweety, your voice assistant. How can I help you?")

    while True:
        data1 = sptxt().lower()

        if "your name" in data1:
            speechtx("My name is Tweety")

        elif "time" in data1:
            time = datetime.datetime.now().strftime("%I:%M %p")
            speechtx(f"The current time is {time}")

        elif "youtube" in data1:
            webbrowser.open("https://www.youtube.com/")
            speechtx("Opening YouTube")

        elif "python page" in data1:
            webbrowser.open("https://pypi.org/")
            speechtx("Opening Python page")

        elif "joke" in data1:
            joke1 = pyjokes.get_joke(language="en", category="neutral")
            print(joke1)
            speechtx(joke1)

        elif "exit" in data1 or "quit" in data1:
            speechtx("Thank you! Have a nice day.")
            print("Exiting...")
            break
