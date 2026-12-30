Mangalore Weather App

Description:
A Python-based terminal application that fetches current weather information for Mangalore using the Open-Meteo API.

Features:
- Fetches current weather data.
- Displays temperature in °C.
- Displays relative humidity in %.
- Displays wind speed in km/h.
- Handles API and network errors.

API Used:
Open-Meteo API

Endpoint:
"https://api.open-meteo.com/v1/forecast"

Technologies Used:
- Python
- Requests library
- Open-Meteo API

Installation:
1. Clone this repository.
2. Open the project folder in VS Code.
3. Install dependencies:
   pip install -r requirements.txt

How to Run:
    python app.py

Project Structure:
weather_app/
├── app.py
├── requirements.txt
├── .gitignore
└── README.md

API Integration:
The API integration code is available in "app.py".

The application sends a GET request to Open-Meteo, processes the JSON response, and displays the current weather information in the terminal.