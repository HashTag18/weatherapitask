import os, sys, requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("WEATHERAPI_KEY")
if not API_KEY:
    print("Error: WEATHERAPI_KEY not found.")
    sys.exit(1)

def fetch(city):
    try:
        r = requests.get(
        "https://api.weatherapi.com/v1/current.json",
            params={"key": API_KEY, "q": city, "aqi": "yes"},
            timeout=6
        )
        r.raise_for_status()
        return r.json()
    except:
        return None

def recommend(d):
    c = d["current"]
    t = c["temp_c"]
    pm = c["air_quality"]["pm2_5"]
    if pm > 150: return "❌ Very bad air — avoid going out."
    if pm > 75:  return "⚠️ Moderate pollution — limit outdoor activity."
    if 8 <= t <= 32 and pm < 75: return "✔ Good day for a walk!"
    if t > 32: return "🔥 Too hot — avoid strenuous activity."
    return "ℹ No specific recommendation."

def main():
    city = input("Enter city name: ").strip()
    if not city: return print("Please enter a city.")
    data = fetch(city)
    if not data: return print("Could not fetch weather / AQI.")
    loc, cur = data["location"], data["current"]
    print(f"\nWeather in {loc['name']}, {loc['country']}")
    print(f"Condition: {cur['condition']['text']}")
    print(f"Temperature: {cur['temp_c']}°C   Humidity: {cur['humidity']}%")
    print(f"PM2.5: {cur['air_quality']['pm2_5']:.2f}")
    print("\nRecommendation:", recommend(data))
    return None


if __name__ == "__main__":
    main()
