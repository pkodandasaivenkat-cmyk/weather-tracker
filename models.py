from dataclasses import dataclass
from datetime import datetime

@dataclass
class WeatherData:
    city: str
    temperature: float
    humidity: int
    wind_speed: float
    weather_code: int
    description: str
    timestamp: datetime = None

    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()

    def __str__(self):
        return (f"{self.city}: {self.temperature}°C | "
                f"Humidity: {self.humidity}% | "
                f"Wind: {self.wind_speed} km/h | "
                f"{self.description}")