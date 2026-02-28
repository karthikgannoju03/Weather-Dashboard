import requests
import json
import time
from pathlib import Path
from typing import Optional, Dict
from .config import API_KEY, BASE_URL, CACHE_DURATION


class WeatherAPI:
    def __init__(self):
        self.api_key = API_KEY
        self.base_url = BASE_URL
        self.cache_dir = Path("data/cache")
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    def _get_cache(self, key: str):
        file = self.cache_dir / f"{key}.json"
        if file.exists():
            if time.time() - file.stat().st_mtime < CACHE_DURATION:
                with open(file, "r") as f:
                    return json.load(f)
        return None

    def _save_cache(self, key: str, data: Dict):
        file = self.cache_dir / f"{key}.json"
        with open(file, "w") as f:
            json.dump(data, f, indent=2)

    def _request(self, endpoint: str, params: Dict):
        params["appid"] = self.api_key
        params["units"] = "metric"
        try:
            response = requests.get(f"{self.base_url}/{endpoint}", params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print("API Error:", e)
            return None

    def get_current_weather(self, city: str) -> Optional[Dict]:
        cache_key = f"current_{city}"
        cached = self._get_cache(cache_key)
        if cached:
            return cached

        data = self._request("weather", {"q": city})
        if data:
            self._save_cache(cache_key, data)
        return data

    def get_forecast(self, city: str):
        return self._request("forecast", {"q": city})