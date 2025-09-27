import speech_recognition as sr
import pyttsx3
import datetime
import requests

# Initialize the speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 150)  # Speed of speech

def speak(text):
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio)
        print(f"You said: {command}")
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        return ""
    except sr.RequestError:
        speak("Network error.")
        return ""

def get_weather(city="Hyderabad"):
    api_key = "your_openweathermap_api_key"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url).json()
    if response.get("main"):
        temp = response["main"]["temp"]
        desc = response["weather"][0]["description"]
        speak(f"The current temperature in {city} is {temp}°C with {desc}.")
    else:
        speak("Sorry, I couldn't fetch the weather.")

def get_news():
    url = "https://newsapi.org/v2/top-headlines?country=in&apiKey=your_newsapi_key"
    response = requests.get(url).json()
    articles = response.get("articles", [])[:3]
    if articles:
        speak("Here are the top headlines:")
        for article in articles:
            speak(article["title"])
    else:
        speak("No news available right now.")

def set_reminder(task):
    time_now = datetime.datetime.now().strftime("%H:%M")
    speak(f"Reminder set for: {task} at {time_now}")

def main():
    speak("Hi Akshara! I'm your voice assistant. What can I do for you?")
    while True:
        command = listen()
        if "weather" in command:
            speak("Which city?")
            city = listen()
            get_weather(city)
        elif "news" in command:
            get_news()
        elif "reminder" in command:
            speak("What should I remind you about?")
            task = listen()
            set_reminder(task)
        elif "stop" in command or "exit" in command:
            speak("Goodbye! Have a great day.")
            break
        elif command:
            speak("Sorry, I don't understand that yet.")

if __name__ == "__main__":
    main()
