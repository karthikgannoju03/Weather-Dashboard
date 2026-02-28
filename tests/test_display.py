def test_display_import():
    from weather_app.weather_display import display_current
    assert callable(display_current)