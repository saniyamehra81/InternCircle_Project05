import os
from datetime import datetime
from typing import Any, Dict

import requests
from dotenv import load_dotenv
from requests.exceptions import RequestException


load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
CURRENT_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"
TIMEOUT = 15


class WeatherAPIError(Exception):
    """Raised when the weather service cannot return usable weather data."""


def _request_json(url: str, city: str) -> Dict[str, Any]:
    if not API_KEY:
        raise WeatherAPIError(
            "API key not found. Add OPENWEATHER_API_KEY to your .env file."
        )

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
    }

    try:
        response = requests.get(url, params=params, timeout=TIMEOUT)

        if response.status_code == 401:
            raise WeatherAPIError(
                "API key is invalid or not active yet. Check the key and try again later."
            )
        if response.status_code == 404:
            raise WeatherAPIError(
                f"City '{city}' was not found. Check the spelling and try again."
            )
        if response.status_code == 429:
            raise WeatherAPIError(
                "API request limit reached. Wait before making another request."
            )

        response.raise_for_status()
        return response.json()

    except WeatherAPIError:
        raise
    except RequestException as error:
        raise WeatherAPIError(f"Network/API request failed: {error}") from error
    except ValueError as error:
        raise WeatherAPIError("The API returned an invalid JSON response.") from error


def get_weather(city: str) -> Dict[str, Any]:
    """Fetch current conditions and a short forecast for a city."""
    current = _request_json(CURRENT_URL, city)
    forecast_data = _request_json(FORECAST_URL, city)

    try:
        current_main = current["main"]
        current_weather = current["weather"][0]
        city_name = current["name"]
        country = current["sys"]["country"]

        # OpenWeatherMap forecast entries are 3-hour intervals.
        # Select the first forecast entry at least 6 hours in the future.
        forecast_items = forecast_data["list"]
        now = datetime.now().astimezone()
        selected = None

        for item in forecast_items:
            forecast_time = datetime.fromtimestamp(
                item["dt"], tz=now.tzinfo
            )
            if (forecast_time - now).total_seconds() >= 6 * 60 * 60:
                selected = item
                break

        if selected is None:
            selected = forecast_items[0]

        forecast_description = selected["weather"][0]["description"]
        forecast_temp = selected["main"]["temp"]
        forecast_time_text = datetime.fromtimestamp(
            selected["dt"], tz=now.tzinfo
        ).strftime("%a %I:%M %p")

        return {
            "city": city_name,
            "country": country,
            "temperature": round(current_main["temp"], 1),
            "feels_like": round(current_main["feels_like"], 1),
            "humidity": current_main["humidity"],
            "description": current_weather["description"],
            "forecast": (
                f"{forecast_description.capitalize()}, "
                f"{round(forecast_temp, 1)} °C around {forecast_time_text}"
            ),
        }
    except (KeyError, IndexError, TypeError) as error:
        raise WeatherAPIError(
            "The API response was missing expected weather fields."
        ) from error
