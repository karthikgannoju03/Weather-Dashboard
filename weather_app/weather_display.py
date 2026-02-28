from colorama import Fore, Style, init

init(autoreset=True)


def display_current(weather):
    print(Fore.CYAN + "\n🌤️ WEATHER DASHBOARD")
    print("=" * 30)
    print(f"Location: {weather['city']}, {weather['country']}")
    print(f"Temperature: {weather['temperature']}°C")
    print(f"Feels Like: {weather['feels_like']}°C")
    print(f"Condition: {weather['description']}")
    print(f"Humidity: {weather['humidity']}%")
    print(f"Wind Speed: {weather['wind_speed']} m/s")
    print(f"Sunrise: {weather['sunrise']}")
    print(f"Sunset: {weather['sunset']}")


def display_forecast(forecast):
    print("\n5-Day Forecast")
    print("-" * 30)
    for day in forecast:
        print(f"{day['date']} | {day['temp']}°C | {day['description']}")