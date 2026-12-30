import requests
url="https://api.open-meteo.com/v1/forecast"
weather={"latitude":12.9156,"longitude":74.856,"current": "temperature_2m,relative_humidity_2m,wind_speed_10m",}
try: 
    print("----------MANGALORE WEATHER REPORT----------")
    response=requests.get(url,params=weather)
    data=response.json()
    current=data["current"]

    humidity=current["relative_humidity_2m"]
    wind_speed=current["wind_speed_10m"]
    temperature=current["temperature_2m"]

    print(f"TEMEPRATURE: {temperature}°C")
    print(f"HUMIDITY: {humidity}%")
    print(f"WIND SPEED: {wind_speed}km/h")

except Exception as e:
    print("connection error!! turn on your internet")    
except (KeyError,ValueError):
    print("unexpected API response!!!")