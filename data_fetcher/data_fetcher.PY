"""
data_fetcher.py

Handles:
- Weather API (OpenWeatherMap)
- AQI API
- Fallback simulation (critical for demo)
"""

import requests
import random


# ================================
# 🔧 CONFIG
# ================================

API_KEY = "YOUR_API_KEY"  # replace or keep empty for fallback
BASE_WEATHER_URL = "http://api.openweathermap.org/data/2.5/weather"
BASE_AQI_URL = "http://api.openweathermap.org/data/2.5/air_pollution"


# ================================
# 🌧️ WEATHER FETCH
# ================================

def fetch_weather(location="Delhi"):
    try:
        params = {
            "q": location,
            "appid": API_KEY,
            "units": "metric"
        }

        response = requests.get(BASE_WEATHER_URL, params=params, timeout=3)
        data = response.json()

        rainfall = data.get("rain", {}).get("1h", 0)
        temperature = data["main"]["temp"]

        return {
            "rainfall": rainfall,
            "temperature": temperature
        }

    except Exception:
        return None


# ================================
# 🌫️ AQI FETCH
# ================================

def fetch_aqi(lat=28.6139, lon=77.2090):  # Delhi coords
    try:
        params = {
            "lat": lat,
            "lon": lon,
            "appid": API_KEY
        }

        response = requests.get(BASE_AQI_URL, params=params, timeout=3)
        data = response.json()

        aqi = data["list"][0]["main"]["aqi"] * 100  # scale approx

        return {
            "aqi": aqi
        }

    except Exception:
        return None


# ================================
# 🚨 FALLBACK SYSTEM (CRITICAL)
# ================================

def fallback_data():
    print("⚠️ SIMULATION MODE ACTIVATED")

    return {
        "location": "Delhi",
        "rainfall": random.randint(60, 100),
        "aqi": random.randint(350, 500),
        "temperature": random.randint(40, 48),
        "flood_risk": round(random.uniform(0.6, 0.9), 2),
        "curfew": random.choice([0, 1])
    }


# ================================
# 🚀 MAIN FETCH FUNCTION
# ================================

def get_real_time_data(location="Delhi"):

    weather = fetch_weather(location)
    aqi = fetch_aqi()

    if weather is None or aqi is None:
        return fallback_data(), "SIMULATION"

    print("🌐 LIVE DATA MODE")

    return {
        "location": location,
        "rainfall": weather["rainfall"],
        "aqi": aqi["aqi"],
        "temperature": weather["temperature"],
        "flood_risk": round(random.uniform(0.5, 0.9), 2),  # mock
        "curfew": random.choice([0, 1])
    }, "LIVE"