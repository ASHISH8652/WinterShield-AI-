
"""
WinterShield AI - Open-Meteo Integration

Fetches current weather and air-quality data
from the Open-Meteo public APIs.
"""

import asyncio
import httpx


WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
AIR_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

REQUEST_TIMEOUT = 20


async def fetch_open_meteo_data(latitude, longitude):
    """
    Fetch weather and air-quality data for a location.

    Returns the raw weather and air-quality API responses.
    """

    weather_params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m",
        "hourly": "visibility",
        "timezone": "auto"
    }

    air_params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "us_aqi",
        "timezone": "auto"
    }

    async with httpx.AsyncClient(timeout=REQUEST_TIMEOUT) as client:

        weather_response, air_response = await asyncio.gather(
            client.get(WEATHER_URL, params=weather_params),
            client.get(AIR_URL, params=air_params)
        )

        weather_response.raise_for_status()
        air_response.raise_for_status()

        weather_data = weather_response.json()
        air_data = air_response.json()

    # Validate the essential API response structure.
    if not isinstance(weather_data.get("current"), dict):
        raise ValueError("Weather API returned invalid current data.")

    if not isinstance(weather_data.get("hourly"), dict):
        raise ValueError("Weather API returned invalid hourly data.")

    if not isinstance(air_data.get("current"), dict):
        raise ValueError("Air-quality API returned invalid current data.")

    return {
        "weather": weather_data,
        "air_quality": air_data
    }
