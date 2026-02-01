import tkinter as tk
from tkinter import messagebox
import speech_recognition as sr
import requests

def get_city_from_voice():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Speak the city name:")
        try:
            audio = recognizer.listen(source, timeout=5)
            city = recognizer.recognize_google(audio)
            print("You said:", city)
            return city
        except sr.WaitTimeoutError:
            print("Listening timed out.")
            return None
        except sr.UnknownValueError:
            print("Sorry, could not understand.")
            return None
        except sr.RequestError:
            print("Could not request results. Check internet.")
            return None

def get_weather(city, api_key="2897171b9d687364ee6a265085bd2694"):
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }
    response = requests.get(base_url, params=params)
    if response.status_code != 200:
        print("Weather API Error:", response.text)
        return None

    data = response.json()
    weather = {
        "temperature": data["main"]["temp"],
        "description": data["weather"][0]["description"],
    }
    return weather

def recommend_outfit(temp):
    if temp > 30:
        return "It's hot. Wear light clothes like t-shirts and shorts."
    elif 20 <= temp <= 30:
        return "It's warm. Wear comfortable clothes like jeans and a t-shirt."
    elif 10 <= temp < 20:
        return "It's cool. Wear a jacket or sweater."
    else:
        return "It's cold. Wear a coat, scarf, and warm clothes."

def run_gui():
    def get_weather_info():
        result.set("Listening...")
        app.update()

        city = get_city_from_voice()
        if not city:
            result.set("Could not recognize your voice. Try again.")
            return

        weather = get_weather(city)
        if not weather:
            result.set(f"Could not find weather for: {city}")
            return

        outfit = recommend_outfit(weather['temperature'])
        info = (f"City: {city.title()}\n"
                f"Weather: {weather['description'].capitalize()}\n"
                f"Temperature: {weather['temperature']}°C\n\n"
                f"Recommended Outfit:\n{outfit}")
        result.set(info)

    app = tk.Tk()
    app.title("Live Weather Notifier Using AI")
    app.geometry("450x300")

    tk.Label(app, text="Click to get weather by voice input",
             font=("Arial", 12)).pack(pady=10)

    tk.Button(app, text="Get Weather", command=get_weather_info,
              font=("Arial", 12), bg="skyblue").pack(pady=10)

    result = tk.StringVar()
    tk.Label(app, textvariable=result, wraplength=400,
             font=("Arial", 10), justify="left").pack(pady=20)

    app.mainloop()

if __name__ == "__main__":
    run_gui()
