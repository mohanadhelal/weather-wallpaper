from datetime import datetime
import requests

def fetch_weather_data(city, api_key):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }
    response = requests.get(url, params=params)
    return response.json()

def get_temperature(x):
    return x['main']['temp']
def get_weather_id(x):
    return x['weather'][0]['id']
def get_time(x):
    ''' here it gets the time of your local machine and assumethat it is the time of your city''' 
    timestamp = x['dt']
    return datetime.fromtimestamp(timestamp).strftime('%H:%M:%S')
