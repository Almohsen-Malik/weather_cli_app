# Weather App with a Public API

## Description
A Python application that fetches real-time weather data from a public API (OpenWeatherMap) and displays it to the user. Users can enter a city name and retrieve current weather conditions including temperature, humidity, wind speed, and weather descriptions.

## Features
- Real-time weather data fetching from OpenWeatherMap API
- Search weather by city name
- Display current temperature, "feels like" temperature, and weather conditions
- Show humidity, wind speed, and atmospheric pressure
- User-friendly command-line interface
- Secure API key handling
- Error handling for invalid cities and network issues

## Concepts Practiced
- Making HTTP API requests using the `requests` library
- Parsing JSON data from API responses
- Handling API keys securely (environment variables)
- Error handling and user input validation
- Working with external APIs and rate limiting
- Implement caching to reduce API calls
- Command-line user interface design

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup
1. Clone or download this project
2. Install required dependencies:
   ```bash
   pip install requests
   ```
3. Get a free API key from [OpenWeatherMap](https://openweathermap.org/api)
4. Set your API key as an environment variable:
   ```bash
   export OPENWEATHER_API_KEY="your_api_key_here"
   ```

## Usage
Run the application:
```bash
python main.py
```

Follow the prompts to enter a city name and view the weather information.

## Project Structure
```
weather_app/
├── main.py          # Main application file
└── README.md        # This file
```

## Dependencies
- `requests` - For making HTTP requests to the weather API

## Security Notes
- Never hardcode API keys in your code
- Use environment variables to store sensitive information
- Keep your API key private and don't commit it to version control

## Future Enhancements
- Add support for multiple cities
- Display weather forecast (5-day, 7-day)
- Add a graphical user interface (GUI) with Tkinter or PyQt
- Store search history
- Add temperature unit conversion (Celsius/Fahrenheit)
- Implement caching to reduce API calls