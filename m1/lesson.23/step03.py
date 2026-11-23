import requests


# url = "https://httpbin.org/get?price=100&city=moscow"
url = "https://httpbin.org/get"

params = {
    "city": "moscow",
    "price": 100,
    "lang": "ru"
}

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"
}

response = requests.get(url, params=params, headers=headers)

# Исследуем HTTP-запрос
request_url = response.request.url
print(request_url)

request_method = response.request.method
print(request_method)

response_json= response.json()
print(response_json)