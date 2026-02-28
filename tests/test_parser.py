def test_parser_structure():
    sample = {
        "name": "London",
        "sys": {"country": "GB", "sunrise": 1700000000, "sunset": 1700030000},
        "main": {"temp": 10, "feels_like": 8, "humidity": 80},
        "wind": {"speed": 5},
        "weather": [{"description": "clear sky"}]
    }

    from weather_app.weather_parser import parse_current_weather
    result = parse_current_weather(sample)

    assert result["city"] == "London"