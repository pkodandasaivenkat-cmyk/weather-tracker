from weather_api import WeatherAPI
from database import WeatherDatabase

class WeatherApp:
    def __init__(self) -> None:
        self.api = WeatherAPI()
        self.db = WeatherDatabase()

    def show_menu(self):
        print("\n=== Smart Weather Tracker ===")
        print("1. Get current weather")
        print("2. View history")
        print("3. Average temperature for a city")
        print("4. Exit")

    def run(self):
        while True:
            self.show_menu()
            choice = input("Choose option: ").strip()

            if choice == "1":
                self.get_weather()
            elif choice == "2":
                self.get_history()
            elif choice == "3":
                self.get_average_weather()
            elif choice == "4":
                print("Thanks for visiting!")
                break
            else:
                print('INVALID CHOICE')

    def get_weather(self):
        city = input('Enter name of the city: ').strip()
        if not city:
            print('Name cannot be empty')
            return

        try:
            weather = self.api.get_weather(city)
            print("\n" + str(weather))
            self.db.save_weather(weather)
            print("Saved to history")
        except Exception as e:
            print(f' Error: "{e}"')

    def get_history(self):
        city = input("Filter by city (leave empty for all): ").strip() or None
        rows = self.db.get_history(city)

        if not rows:
            print("No history found")
            return

        print("\n--- Weather History ---")
        for row in rows:
            print(f"{row[7][:19]} | {row[1]}: {row[2]}°C | {row[6]}")

    def get_average_weather(self):
        city = input("Enter city: ").strip()
        avg = self.db.get_average_weather(city)
        if avg is not None:
            print(f"Average temperature in {city}: {avg}°C")
        else:
            print("No data for this city yet")

if __name__ == "__main__":
    app = WeatherApp()
    app.run()




            