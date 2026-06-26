import requests

from .exceptions import CityNotFoundError, WeatherAPIError



def get_coordinates(city_name: str) -> dict:

    url = "https://geocoding-api.open-meteo.com/v1/search"


    params = {
        "name": city_name,
        "count": 1
    }


    try:

        response = requests.get(
            url,
            params=params,
            timeout=5
        )


        response.raise_for_status()


        data = response.json()



    except requests.RequestException as error:

        raise WeatherAPIError(
            f"Geocoding request failed: {error}"
        )



    if "results" not in data:

        raise CityNotFoundError(
            f"City '{city_name}' not found"
        )



    location = data["results"][0]


    return {
        "name": location["name"],
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "country": location.get(
            "country",
            "Unknown"
        )
    }