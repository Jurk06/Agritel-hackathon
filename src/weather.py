# import required modules
import requests,json
import os
from dotenv import load_dotenv

load_dotenv()
api_key =os.getenv("WEATHER_API_KEY") 

def get_weather(input_city):
    
    base_url = "http://api.openweathermap.org/data/2.5/weather"

    url=f"{base_url}?q={input_city}&appid={api_key}"
    r = requests.get(url)
    data = r.json()
    return data
