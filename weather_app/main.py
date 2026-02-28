from weather_app.weather_api import WeatherAPI
from weather_app.weather_parser import parse_current_weather, parse_forecast
from weather_app.weather_display import display_current, display_forecast


def main():
    api = WeatherAPI()

    while True:
        city = input("\nEnter city name (or 'quit'): ")

        if city.lower() == "quit":
            break

        current_data = api.get_current_weather(city)
        forecast_data = api.get_forecast(city)

        if current_data:
            parsed_current = parse_current_weather(current_data)
            display_current(parsed_current)

        if forecast_data:
            parsed_forecast = parse_forecast(forecast_data)
            display_forecast(parsed_forecast)


if __name__ == "__main__":
    main()