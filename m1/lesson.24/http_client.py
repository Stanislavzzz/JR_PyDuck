import requests


url = "http://127.0.0.1:5002/images"

data = {
    "name": "Bob",
    "age": 32
}


# response = requests.get(url)
response = requests.post(url, data=data)

if response.ok:
    res = response.text
    print(res)
