import requests
from dotenv import load_dotenv
import os
from dataclasses import dataclass


load_dotenv()
api_key = os.getenv('API_KEY')

@dataclass
class WeatherData:
    main: str
    description: str
    icon: str
    temp: int
    feels_like: int
    humidity: int

    

def get_lat_lon(city_name, state_code, country_code, API_key):
    resp=requests.get(f'http://api.openweathermap.org/geo/1.0/direct?q={city_name},{state_code},{country_code}&appid={API_key}').json()
    data = resp[0]
    lat, lon = data['lat'], data['lon']
    return lat, lon
    
def get_current_weather(lat, lon, API_key):
    resp=requests.get(f'https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_key}&units=metric').json()
    data = WeatherData(
        main=resp.get('weather')[0].get('main'),
        description=resp.get('weather')[0].get('description'),
        icon=resp.get('weather')[0].get('icon'),
        temp=int(resp.get('main').get('temp')),
        feels_like=int(resp.get('main').get('feels_like')),
        humidity=resp.get('main').get('humidity')
    )

    return data


def main(city_name, state_code, country_code):
    lat, lon = get_lat_lon(city_name, state_code, country_code, api_key)
    weather = get_current_weather(lat, lon, api_key)
    return weather


if __name__ == "__main__":
    lat, lon = get_lat_lon("Lahore", "PB", "PK", api_key)
    print(get_current_weather(lat, lon, api_key))




