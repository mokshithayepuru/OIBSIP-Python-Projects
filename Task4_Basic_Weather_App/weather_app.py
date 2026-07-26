import requests

# Replace this with your own OpenWeatherMap API key
API_KEY = "ab74c7af3c9d06c1b0bab1375f91dc8a"

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

while True:
    print("\n===== Basic Weather App =====")

    city = input("Enter city name (or type 'exit' to quit): ").strip()

    if city.lower() == "exit":
        print("Thank you for using the Weather App!")
        break

    if not city:
        print("Error: City name cannot be empty.")
        continue

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        data = response.json()

        if response.status_code == 200:
            temp_c = data["main"]["temp"]
            temp_f = (temp_c * 9 / 5) + 32
            humidity = data["main"]["humidity"]
            weather = data["weather"][0]["description"]
            wind = data["wind"]["speed"]

            print("\n========== WEATHER ==========")
            print("City:", data["name"])
            print(f"Temperature: {temp_c:.2f} °C")
            print(f"Temperature: {temp_f:.2f} °F")
            print("Humidity:", humidity, "%")
            print("Condition:", weather.title())
            print("Wind Speed:", wind, "m/s")
            print("=============================")

        elif response.status_code == 401:
            print("\n❌ Invalid API Key.")
            print("Please check your API key.")

        elif response.status_code == 404:
            print("\n❌ City not found.")

        else:
            print("\nError:", data.get("message", "Unknown error"))

    except requests.exceptions.Timeout:
        print("Request timed out.")

    except requests.exceptions.ConnectionError:
        print("No internet connection.")

    except Exception as e:
        print("Unexpected Error:", e)