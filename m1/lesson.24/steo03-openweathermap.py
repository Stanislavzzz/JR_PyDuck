import requests

from config import TOKEN_OPENWEATHERMAP


def get_weather(our_city="Москва"):

    API_key = TOKEN_OPENWEATHERMAP
    city = our_city
    lang = "ru"
    units = "metric"

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "lang": lang,
        "units": units,
        "appid": API_key
    }

    response = requests.get(url, params=params)

    print(response.status_code)
    if response.ok:
        data = response.json()
        weather = data.get("main").get("temp")
        return weather

    return None

if __name__ == '__main__':
    w = get_weather("Париж")
    print(w)