
"""
WinterShield AI - Environment Service

Processes weather and air-quality data retrieved
through the Open-Meteo integration.
"""

from datetime import datetime

from backend.integrations.open_meteo import fetch_open_meteo_data


def _parse_api_time(value):
    """Convert an API timestamp into a datetime object."""

    if not isinstance(value, str):
        raise ValueError("Invalid timestamp received from weather API.")

    try:
        return datetime.fromisoformat(value)
    except ValueError as error:
        raise ValueError("Invalid timestamp received from weather API.") from error


async def get_environment_data(latitude, longitude):
    """
    Fetch and process environmental data for a location.

    Returns:
        temperature, visibility, AQI, wind speed,
        timestamps, coordinates and measurement units.
    """

    data = await fetch_open_meteo_data(latitude, longitude)

    weather = data["weather"]
    air = data["air_quality"]

    current = weather["current"]
    hourly = weather["hourly"]
    air_current = air["current"]

    # Validate required weather observations.
    temperature = current.get("temperature_2m")
    wind_speed = current.get("wind_speed_10m")
    aqi = air_current.get("us_aqi")

    times = hourly.get("time")
    visibility_values = hourly.get("visibility")

    if temperature is None or wind_speed is None or aqi is None:
        raise ValueError("Environmental data is incomplete.")

    if not isinstance(times, list) or not isinstance(visibility_values, list):
        raise ValueError("Visibility data is unavailable.")

    if not times or len(times) != len(visibility_values):
        raise ValueError("Invalid visibility observations received.")

    if not all(isinstance(value, (int, float)) for value in (
        temperature, wind_speed, aqi
    )):
        raise ValueError("Environmental measurements are invalid.")

    # Find the visibility observation closest to current weather time.
    current_time = _parse_api_time(current["time"])

    parsed_times = [
        _parse_api_time(value)
        for value in times
    ]

    closest_index = min(
        range(len(parsed_times)),
        key=lambda index: abs(
            (parsed_times[index] - current_time).total_seconds()
        )
    )

    visibility = visibility_values[closest_index]

    if visibility is None or not isinstance(visibility, (int, float)):
        raise ValueError("Visibility measurement is unavailable.")

    if min(visibility, aqi, wind_speed) < 0:
        raise ValueError("Invalid negative environmental measurement.")

    return {
        "temperature": temperature,
        "visibility": visibility,
        "aqi": aqi,
        "wind_speed": wind_speed,

        "weather_time": current["time"],
        "air_quality_time": air_current["time"],
        "visibility_time": times[closest_index],

        "requested_coordinates": {
            "latitude": latitude,
            "longitude": longitude
        },

        "weather_model_coordinates": {
            "latitude": weather.get("latitude"),
            "longitude": weather.get("longitude")
        },

        "air_quality_coordinates": {
            "latitude": air.get("latitude"),
            "longitude": air.get("longitude")
        },

        "units": {
            "temperature": "°C",
            "visibility": "metres",
            "aqi": "US AQI",
            "wind_speed": "km/h"
        }
    }
