from weather_cli import (
    get_coordinates,
    fetch_weather,
    display_weather,
    CityNotFoundError,
    WeatherAPIError
)



def main() -> None:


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