import os
from datetime import datetime
import requests
from dotenv import load_dotenv

load_dotenv()
KEY = os.getenv("OPENWEATHER_KEY")
BASE = "https://api.openweathermap.org/data/2.5/"


def fetch(endpoint, city):
    try:
        response = requests.get(BASE + endpoint, params={
            "q": city, "appid": KEY, "units": "metric"
        }, timeout=10)
        if response.status_code == 401:
            print("Invalid API key. Check your .env file or wait for activation.")
            return None
        if response.status_code == 404:
            print("City not found.")
            return None
        response.raise_for_status()
        return response.json()
    except (requests.exceptions.RequestException, ValueError):
        print("Could not get weather data. Check your internet and try again.")
        return None


def show_weather(city):
    data = fetch("weather", city)
    if not data:
        return
    main = data.get("main", {})
    weather = data.get("weather") or [{}]
    print("\n--- Current Weather ---")
    print("City:", data.get("name", city))
    print("Temperature:", main.get("temp", "N/A"), "C")
    print("Humidity:", main.get("humidity", "N/A"), "%")
    print("Condition:", weather[0].get("description", "N/A"))
    print("Wind:", data.get("wind", {}).get("speed", "N/A"), "m/s")
    forecast = fetch("forecast", city)
    if not forecast:
        return
    print("\n--- Daily Forecast (one reading per day) ---")
    print(f"{'Date':<14}{'Temp (C)':<12}Condition")
    days = {}
    for item in forecast.get("list", []):
        stamp = item.get("dt_txt", "")
        day = stamp[:10]
        if day and (day not in days or stamp[11:16] == "12:00"):
            days[day] = item
    for day, item in sorted(days.items()):
        temp = item.get("main", {}).get("temp", "N/A")
        conditions = item.get("weather") or [{}]
        desc = conditions[0].get("description", "N/A")
        print(f"{day:<14}{str(temp):<12}{desc}")


def main():
    if not KEY or KEY == "your_key_here":
        print("Add your OpenWeather API key to .env first.")
        return
    while True:
        city = input("\nEnter city (blank to exit): ").strip()
        if not city:
            break
        show_weather(city)


if __name__ == "__main__":
    main()
