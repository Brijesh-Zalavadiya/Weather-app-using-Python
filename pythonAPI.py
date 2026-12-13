import requests
import api

def get_weather(city):
    API_KEY = api.API_KEY;
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if response.status_code==200:
            print(f"Weather in {data["name"]}, {data["sys"]["country"]} : ")
            print(f"  Temperature : {data["main"]["temp"]} °C")
            print(f"  Humidity    : {data["main"]["humidity"]} %")
            print(f"  Weather     : {data["weather"][0]["description"]}")
            print(f"  Wind Speed  : {data["wind"]["speed"]} m/s")
            print(f"  Pressure    : {data["main"]["pressure"]} hPa")
        else:
            print(f"City {city} not found. Please check the name and try again")
    except Exception as e:
        raise Exception(str(e))

if __name__ == "__main__":
    city = str(input("Enter a city name : "))
    get_weather(city)