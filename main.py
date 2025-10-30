# Weather App
# simple weather app that fetches real-time weather data from a public API (OpenWeatherMap) and displays it to the user.

# import the required libraries
import requests
from dotenv import load_dotenv
import os
from math import floor

# load the environment variables from the .env file
load_dotenv()

# validate user input
def user_input():
    city = input("Enter a city name: ")
    if type(city) != str:
        raise ValueError("City name must be a string")
    return city

# get coordinates of the city to use in the weather API
def get_city_data(city, api_key, geocode_url):
    response = requests.get(geocode_url)
    if response.status_code != 200:
        raise Exception("Failed to get weather data. Possible reasons: Invalid API key, or network issues")
    elif not response.json():
        raise Exception("Failed to get weather data. Possible reasons: wrong city name")
    return response.json()

# get weather data from the weather API
def get_weather(api_key, weather_url):
    response = requests.get(weather_url)
    return response.json()

# parse coordinates from the city data
def pasre_coordinates(city_data):
    lat = city_data[0]['lat']
    lon = city_data[0]['lon']
    return lat, lon

# display weather data, temperature, feels like, humidity, wind speed, pressure
def display_weather(weather_data, city):
    print(f"Weather in {weather_data['name']}, {city}")
    print(weather_data['weather'][0]['description'])
    print(f"Temperature: {floor(weather_data['main']['temp']-273.15)} C")
    print(f"Feels like: {floor(weather_data['main']['feels_like']-273.15)} C")
    print(f"Humidity: {weather_data['main']['humidity']}%")
    print(f"Wind speed: {weather_data['wind']['speed']} m/s")
    print(f"Pressure: {weather_data['main']['pressure']} hPa")
    

# main function
def main():
    # get the API key from the environment variables
    api_key = os.getenv("OPENWEATHER_API_KEY")

    # get user input
    city = user_input()

    # set the base URL for the geocode API
    geocode_url = f"http://api.openweathermap.org/geo/1.0/direct?q={city}&limit=1&appid={api_key}"

    # get the city data
    city_data = get_city_data(city, api_key, geocode_url)

    # parse the coordinates from the city data
    lat, lon = pasre_coordinates(city_data)

    # set the base URL for the weather API
    weather_url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}"

    # get the weather data
    weather_data = get_weather(api_key, weather_url)

    # display the weather data
    display_weather(weather_data, city)

# run the main function if the script is run as the main program
if __name__ == "__main__":
    main()