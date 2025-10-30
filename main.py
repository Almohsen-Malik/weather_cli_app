# Weather App
# simple weather app that fetches real-time weather data from a public API (OpenWeatherMap) and displays it to the user.

# import the requests library
import requests

# validate user input
def user_input():
    city = input("Enter a city name: ")
    if type(city) != str:
        raise ValueError("City name must be a string")
    return city

# get coordinates of the city to use in the weather API
def get_coordinates(city, api_key):
    
# get weather data from the weather API
def get_weather(lat, lon, api_key):
    

# display weather data
def display_weather(weather):
    print(f"Temperature: {weather['main']['temp']} Kelvin")
    print(f"Feels like: {weather['main']['feels_like']} Kelvin")
    print(f"Weather: {weather['weather'][0]['description']}")
    print(f"Humidity: {weather['main']['humidity']}%")
    print(f"Wind speed: {weather['wind']['speed']} m/s")
    print(f"Pressure: {weather['main']['pressure']} hPa")
    

# main function
def main():
    # set the API key and base URL for the geocode and weather API
    geocode_url = "http://api.openweathermap.org/geo/1.0/direct?q={city}&appid={api_key}"
    weather_url = "http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}"
    api_key = "your_api_key_here"

    city = user_input()
    coordinates = get_coordinates(city, api_key)
    weather = get_weather(coordinates['lat'], coordinates['lon'], api_key)
    display_weather(weather)

# run the main function if the script is run as the main program
if __name__ == "__main__":
    main()