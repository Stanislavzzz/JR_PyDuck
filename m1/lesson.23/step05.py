import requests


# url = "https://httpbin.org/get?price=100&city=moscow"
url = "https://httpbin.org/delete"

# params = {
#     "city": "moscow",
#     "price": 100,
#     "lang": "ru"
# }
#
# headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"
# }

data = {
    "city": "moscow",
    "price": 100,
    "lang": "ru",
    "user": "John Doe",
    "age": 32
}

# response = requests.post(url, data=data)
# response = requests.put(url, json=data)
response = requests.delete(url, json=data)

print(response.status_code)

request_body = response.request.body
print(request_body)

request_url = response.request.url
print(request_url)

request_method = response.request.method
print(request_method)

response_json= response.json()
print(response_json)



url = "https://httpbin.org/user/1"