from weather import WeatherAPIError, get_weather
from cache import get_cached_weather, save_cached_weather


def display_weather(data):
    print("\n" + "=" * 46)
    print(f" WEATHER REPORT: {data['city']}, {data['country']}")
    print("=" * 46)
    print(f"Temperature : {data['temperature']} °C")
    print(f"Feels like  : {data['feels_like']} °C")
    print(f"Humidity    : {data['humidity']}%")
    print(f"Conditions  : {data['description'].capitalize()}")
    print(f"Forecast    : {data['forecast']}")
    print("=" * 46)


def main():
    print("========================================")
    print("       PYTHON WEATHER APPLICATION")
    print("========================================")

    while True:
        city = input("\nEnter city name (or 'q' to quit): ").strip()

        if city.lower() in {"q", "quit", "exit"}:
            print("Goodbye!")
            break

        if not city:
            print("Please enter a city name.")
            continue

        cached = get_cached_weather(city)
        if cached:
            print("(Showing briefly cached result)")
            display_weather(cached)
            continue

        try:
            weather_data = get_weather(city)
            save_cached_weather(city, weather_data)
            display_weather(weather_data)
        except WeatherAPIError as error:
            print(f"\nWeather error: {error}")


if __name__ == "__main__":
    main()
