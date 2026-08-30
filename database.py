import sqlite3
from models import WeatherData

class WeatherDatabase:
    def __init__(self, db_name='weather_history.db'):
        self.db_name = db_name
        self.create_table()

    def create_table(self):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS weather_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    city TEXT NOT NULL,
                    temperature REAL NOT NULL,
                    humidity INTEGER NOT NULL,
                    wind_speed REAL NOT NULL,
                    weather_code INTEGER NOT NULL,
                    description TEXT NOT NULL,
                    timestamp TEXT NOT NULL
                )
            ''')
            conn.commit()
    def save_weather(self, data: WeatherData):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO weather_history
                (city, temperature, humidity, wind_speed, weather_code, description, timestamp)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                data.city,
                data.temperature,
                data.humidity,
                data.wind_speed,
                data.weather_code,
                data.description,
                data.timestamp.isoformat()
            ))
            conn.commit()

    def get_history(self, city: str | None = None, limit: int = 10):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            if city:
                cursor.execute("""
                    SELECT * FROM weather_history
                    WHERE city = ?
                    ORDER BY timestamp DESC
                    LIMIT ?
                """, (city, limit))
            else:
                cursor.execute("""
                    SELECT * FROM weather_history
                    ORDER BY timestamp DESC
                    LIMIT ?
                """, (limit,))
            return cursor.fetchall()

    def get_average_weather(self, city: str) -> float | None:
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT AVG(temperature) FROM weather_history
                WHERE city = ?
            """, (city,))
            result = cursor.fetchone()[0]
            return round(result, 1) if result else None
            