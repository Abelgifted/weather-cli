import requests

from .exceptions import WeatherAPIError



def fetch_weather(latitude: float, longitude: float) -> dict:


    url = "https://api.open-meteo.com/v1/forecast"


    params = {

        "latitude": latitude,

        "longitude": longitude,

        "current_weather": "true",

        "daily": (
            "temperature_2m_max,"
            "temperature_2m_min,"
            "precipitation_sum"
        ),

        "timezone": "auto"

    }



    try:

        response = requests.get(
            url,
            params=params,
            timeout=5
        )


        response.raise_for_status()


        return response.json()



    except requests.RequestException as error:

        raise WeatherAPIError(
            f"Weather request failed: {error}"
        )