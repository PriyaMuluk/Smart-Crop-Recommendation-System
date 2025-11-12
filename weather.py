# # # import requests
# # # import geocoder

# # # def get_weather_data(location, api_key=None):  # No API key needed
# # #     try:
# # #         g = geocoder.osm(location)
# # #         if not g.ok:
# # #             return {"temperature": 25, "humidity": 60, "rainfall": 0}
# # #         lat, lon = g.lat, g.lng
# # #         url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,precipitation&timezone=auto"
# # #         response = requests.get(url)
# # #         response.raise_for_status()
# # #         data = response.json()
# # #         return {
# # #             "temperature": data["current"]["temperature_2m"],
# # #             "humidity": data["current"]["relative_humidity_2m"],
# # #             "rainfall": data["current"]["precipitation"]
# # #         }
# # #     except requests.RequestException:
# # #         return {"temperature": 25, "humidity": 60, "rainfall": 0}


# # import requests

# # def get_weather_data(location):
# #     try:
# #         url = "https://nominatim.openstreetmap.org/search"
# #         params = {
# #             "q": location,
# #             "format": "jsonv2",
# #             "addressdetails": 1,
# #             "limit": 1
# #         }
# #         headers = {
# #             "User-Agent": "CropRecommendationSystem/1.0 (contact@example.com)"
# #         }
# #         response = requests.get(url, params=params, headers=headers, timeout=50)

# #         response.raise_for_status()  # Raises HTTPError for 403/404/500
# #         data = response.json()
# #         if not data:
# #             raise Exception("No location data found")
# #         return data[0]
# #     except Exception as e:
# #         print(f"Weather API Error: {str(e)}")
# #         return None
# import requests

# def get_weather_data(location):
#     try:
#         api_key = "d0d51785d03f0039df1e5fae2bfec349"  # Replace with your OpenWeatherMap API key
#         url = f"https://api.openweathermap.org/data/2.5/weather"
#         params = {"q": location, "appid": api_key, "units": "metric"}

#         response = requests.get(url, params=params, timeout=10)
#         response.raise_for_status()
#         data = response.json()

#         # Extract key weather details
#         temperature = data['main']['temp']
#         humidity = data['main']['humidity']
#         rainfall = data.get('rain', {}).get('1h', 0)  # Rainfall in last hour if available
#         lat = data['coord']['lat']
#         lon = data['coord']['lon']
#         weather_desc = data['weather'][0]['description']

#         print(f"🌦️ Weather fetched for {location}: {temperature}°C, {humidity}% humidity, {rainfall}mm rain")

#         return {
#             "temperature": temperature,
#             "humidity": humidity,
#             "rainfall": rainfall,
#             "weather": weather_desc,
#             "lat": lat,
#             "lon": lon
#         }

#     except Exception as e:
#         print(f"Weather API Error: {str(e)}")
#         return {
#             "temperature": 25,
#             "humidity": 70,
#             "rainfall": 200,
#             "weather": "clear sky",
#             "lat": 0,
#             "lon": 0
#         }
import requests
import time

def get_weather_data(location):
    """
    Fetch live weather data (temperature, humidity, rainfall, etc.) for the given location.
    Uses OpenWeatherMap API.
    """
    try:
        api_key = "d0d51785d03f0039df1e5fae2bfec349"  # 🔑 Replace this with your actual OpenWeatherMap key
        base_url = "https://api.openweathermap.org/data/2.5/weather"

        params = {
            "q": location,
            "appid": api_key,
            "units": "metric",
            "_": time.time()  # force unique request to avoid cache
        }

        headers = {
            "Cache-Control": "no-cache",
            "User-Agent": "CropRecommendationSystem/1.0"
        }

        response = requests.get(base_url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()

        # Extract key values
        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        rainfall = 0.0
        if 'rain' in data and '1h' in data['rain']:
            rainfall = data['rain']['1h']
        elif 'rain' in data and '3h' in data['rain']:
            rainfall = data['rain']['3h']

        lat = data['coord']['lat']
        lon = data['coord']['lon']
        weather_desc = data['weather'][0]['description']

        print(f"🌦️ Real-time weather fetched for {location}: {temperature}°C, {humidity}%, {rainfall}mm rain")

        return {
            "temperature": temperature,
            "humidity": humidity,
            "rainfall": rainfall,
            "weather": weather_desc,
            "lat": lat,
            "lon": lon
        }

    except Exception as e:
        print(f"❌ Weather API Error: {str(e)}")
        # fallback if location not found or API down
        return {
            "temperature": 25,
            "humidity": 70,
            "rainfall": 150,
            "weather": "clear sky",
            "lat": 0,
            "lon": 0
        }

