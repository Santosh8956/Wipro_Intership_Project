# 🌦️ AI-Based Live Weather Forecast & Outfit Recommendation

An AI-powered desktop application that uses **voice recognition** to detect the user's city name, retrieves **real-time weather data** using the OpenWeatherMap API, and provides an **intelligent outfit recommendation** based on the current temperature.

---

## 📌 Project Overview

This project combines **Artificial Intelligence (Speech Recognition)** with **Weather APIs** to create a smart weather assistant.

Instead of typing a city name, users simply **speak the city name**, and the application:

* 🎤 Recognizes the spoken city name
* 🌍 Fetches live weather information
* 🌡️ Displays the current temperature and weather conditions
* 👕 Suggests suitable clothing based on the weather

---

## 🚀 Features

* 🎙️ Voice-based city input using Speech Recognition
* 🌤️ Real-time weather information
* 🌡️ Temperature in Celsius
* 👕 Smart outfit recommendations
* 🖥️ Simple Tkinter GUI
* ⚡ Fast and lightweight desktop application

---

## 🛠️ Technologies Used

| Technology                | Purpose              |
| ------------------------- | -------------------- |
| Python                    | Programming Language |
| Tkinter                   | GUI Development      |
| SpeechRecognition         | Voice Input          |
| Requests                  | API Calls            |
| OpenWeatherMap API        | Live Weather Data    |
| Google Speech Recognition | Speech-to-Text       |

---

## 📂 Project Structure

```text
AI-Weather-Notifier/
│
├── wheather report.py
├── README.md
├── requirements.txt
└── screenshots/
    └── output.png
```

---

## 📦 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/AI-Weather-Notifier.git
```

---

### 2. Navigate to the Project

```bash
cd AI-Weather-Notifier
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

or

```bash
pip install requests SpeechRecognition PyAudio
```

---

## 🔑 OpenWeatherMap API

Create a free API key from:

https://openweathermap.org/api

Replace the API key in the code:

```python
api_key = "YOUR_API_KEY"
```

---

## ▶️ Run the Project

```bash
python main.py
```

---

## 💻 How It Works

1. Launch the application.
2. Click **Get Weather**.
3. Speak the city name clearly.
4. AI converts speech into text.
5. The application requests live weather data.
6. Weather information is displayed.
7. A suitable outfit recommendation is generated.

---

## 🧠 AI Concepts Used

* Speech Recognition
* Voice Input Processing
* Real-Time Data Retrieval
* Rule-Based Recommendation System

---

## 📸 Sample Output

```text
City: Hyderabad

Weather: Clear Sky

Temperature: 32°C

Recommended Outfit:

It's hot.
Wear light clothes like t-shirts and shorts.
```

---

## 📋 Requirements

* Python 3.8+
* Internet Connection
* Microphone
* OpenWeatherMap API Key

---

## 📚 Python Libraries

```text
tkinter
requests
SpeechRecognition
PyAudio
```

---

## 🔮 Future Enhancements

* 🌍 Automatic location detection using GPS/IP
* 📅 7-day weather forecast
* ☔ Rain probability prediction
* 🌡️ Humidity and wind speed display
* 🔊 Voice assistant responses
* 🌙 Dark mode interface
* 📱 Mobile application version
* 🤖 Machine Learning-based outfit recommendations
* 🌐 Multi-language voice support

---

## 👨‍💻 Author

**Santosh Kolagani**

B.Tech – Computer Science & Engineering (Data Science)

GitHub: https://github.com/your-username

---

## 📄 License

This project is licensed under the MIT License.

Feel free to use, modify, and distribute this project for educational and personal purposes.

---

## ⭐ Support

If you found this project useful:

* ⭐ Star this repository
* 🍴 Fork the repository
* 📢 Share it with others

Thank you for visiting this project!
