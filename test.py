import speech_recognition as sr
import pyttsx3

# Initialize text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
        print("Audio captured.")
    try:
        command = recognizer.recognize_google(audio)
        print(f"You said: {command}")
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        return ""
    except sr.RequestError as e:
        speak(f"Network error: {e}")
        return ""

def get_weather(city):
    # Placeholder function
    speak(f"Fetching weather for {city}. (This feature is under development.)")

def get_news():
    # Placeholder function
    speak("Fetching latest news. (This feature is under development.)")

def set_reminder(task):
    # Placeholder function
    speak(f"Reminder set for: {task}")

def main():
    speak("Hi Akshara! I'm your voice assistant. What can I do for you?")
    while True:
        command = listen()

        if "weather" in command:
            speak("Which city?")
            city = listen()
            if city:
                get_weather(city)
        elif "news" in command:
            get_news()
        elif "reminder" in command:
            speak("What should I remind you about?")
            task = listen()
            if task:
                set_reminder(task)
        elif "stop" in command or "exit" in command:
            speak("Goodbye! Have a great day.")
            break
        elif command:
            speak("Sorry, I don't understand that yet.")

if __name__ == "__main__":
    main()

