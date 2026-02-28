# Week 6 – Weather Dashboard Application

## Overview
A command-line weather dashboard built using OpenWeatherMap API.

## Features
- Current weather by city
- 5-day forecast
- API response caching
- Error handling
- Colored CLI output
- Modular structure
- Unit tested

## Setup

1. Clone repository
2. Create virtual environment
3. Install dependencies

        pip install -r requirements.txt

4. Create `.env` file and add:

        WEATHER_API_KEY=your_api_key_here

5. Run application

        python -m weather_app.main

6. Run tests

        pytest

## Tech Used
- Python
- Requests
- dotenv
- colorama
- pytest