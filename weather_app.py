import requests


class CityNotFoundError(Exception):
    pass


class WeatherAPIError(Exception):
    pass



def get_coordinates(city_name: str) -> dict:
    """
    Converts city name into coordinates using Open-Meteo geocoding API.
    """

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






def fetch_weather(latitude: float, longitude: float) -> dict:
    """
    Fetches weather data from Open-Meteo forecast API.
    """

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







def display_weather(city: str, weather_data: dict) -> None:
    """
    Displays readable weather information.
    """

    current = weather_data["current_weather"]

    daily = weather_data["daily"]



    temperature = current["temperature"]

    windspeed = current["windspeed"]



    today_high = daily["temperature_2m_max"][0]

    today_low = daily["temperature_2m_min"][0]

    precipitation = daily["precipitation_sum"][0]



    print("\n" + "=" * 35)

    print(f"Weather Report: {city}")

    print("=" * 35)


    print(
        f"Current Temperature: {temperature}°C"
    )

    print(
        f"Wind Speed: {windspeed} km/h"
    )


    print()

    print(
        f"Today's High: {today_high}°C"
    )

    print(
        f"Today's Low: {today_low}°C"
    )

    print(
        f"Precipitation: {precipitation} mm"
    )


    print("=" * 35)







def main() -> None:
    """
    Main application loop.
    """


    while True:


        city = input(
            "\nEnter city name (or quit): "
        ).strip()



        if city == "" or city.lower() == "quit":

            print("Goodbye!")

            break




        try:


            location = get_coordinates(city)



            weather = fetch_weather(

                location["latitude"],

                location["longitude"]

            )



            display_weather(

                f"{location['name']}, {location['country']}",

                weather

            )




        except CityNotFoundError as error:


            print(error)




        except WeatherAPIError as error:


            print(error)






if __name__ == "__main__":

    main()



print(fetch_weather(6.45, 3.39))