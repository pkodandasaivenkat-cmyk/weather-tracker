import requests
from models import WeatherData

# Simple weather code → description mapping
WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow",
    80: "Rain showers",
    95: "Thunderstorm",
}

class WeatherAPI:
    def __init__(self):
        self.geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        self.weather_url = "https://api.open-meteo.com/v1/forecast"

    def get_coordinates(self, city: str):
        params = {
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json",
        }
        response = requests.get(self.geo_url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        if not data.get('results'):
            raise ValueError(f'City "{city}" not found')

        result = data["results"][0]
        return result["latitude"], result["longitude"], result["name"]

    def get_weather(self, city:str) -> WeatherData:
        lat, lon, city_name = self.get_coordinates(city)
        params = {
            "latitude": lat,
            "longitude": lon,
            "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code",
            "timezone": "auto",
        }

        response = requests.get(self.weather_url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        current = data["current"]
        code = current["weather_code"]

        return WeatherData(
            city=city_name,
            temperature=current["temperature_2m"],
            humidity=current["relative_humidity_2m"],
            wind_speed=current["wind_speed_10m"],
            weather_code=code,
            description=WEATHER_CODES.get(code, "Unknown")
        )