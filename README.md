# Weather App with Live OpenWeather API
InternCircle Project 05 | Python | Manali Jagtap

A command-line app showing current temperature, humidity, conditions, wind and a five-day forecast (one reading per available day). Uses OpenWeather current weather and forecast endpoints.

## Setup
1. Install Python 3.10+ and open this folder in VS Code.
2. Create an account at https://openweathermap.org/ and obtain a key from your API keys page. Check the plan and usage limits before use; activation may take time.
3. Copy `.env.example` to `.env` and replace `your_key_here` with your key. Never upload `.env`.
4. In the terminal run:
   ```
   python -m pip install -r requirements.txt
   python weather_app.py
   ```
5. Enter a city, such as Mumbai. Press Enter on an empty city to exit.

## Security
The key is loaded from `.env` via python-dotenv. `.gitignore` excludes it. Check `git status` before publishing. Rotate the key if exposed. Do not include it in screenshots.

## Error handling
Unknown cities, invalid keys and network failures show friendly messages. Requests have a 10-second timeout.

## Testing and submission
Run with at least five cities (Mumbai, London, Delhi, Tokyo, Paris). Try an invalid city too. Capture a screenshot of a real result without exposing the key. Upload the code, README, requirements, .gitignore, .env.example and screenshot to GitHub; submit the repository link on InternCircle. Live API results require your own key and internet connection.
