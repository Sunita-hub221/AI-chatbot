import speech_recognition as sr
import pyttsx3
from chatbot import get_response

# Initialize
recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    print("Bot:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("You:", text)
        return text
    except:
        return ""

# Main loop
while True:
    user_input = listen()

    if user_input.lower() in ["exit", "quit", "bye"]:
        speak("Goodbye!")
        break

    response = get_response(user_input)
    speak(response)