def display_weather(city: str, weather_data: dict) -> None:


    current = weather_data["current_weather"]

    daily = weather_data["daily"]



    temperature = current["temperature"]

    windspeed = current["windspeed"]



    high = daily["temperature_2m_max"][0]

    low = daily["temperature_2m_min"][0]

    rain = daily["precipitation_sum"][0]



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
        f"Today's High: {high}°C"
    )


    print(
        f"Today's Low: {low}°C"
    )


    print(
        f"Precipitation: {rain} mm"
    )


    print("=" * 35)