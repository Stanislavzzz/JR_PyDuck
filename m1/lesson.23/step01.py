import requests


url = "https://httpbin.org/get"
# url = "https://nalog.ru"

response = requests.get(url)

print(response)
print(type(response))

# Исследуем HTTP-запрос
request_url = response.request.url
print(request_url)

request_headers = response.request.headers
print(request_headers)

request_body = response.request.body
print(request_body)

request_method = response.request.method
print(request_method)

print("*" * 50)

# Исследуем HTTP-ответ
status_code = response.status_code
print(status_code)
status_reason = response.reason
print(status_reason)

print(response.ok)

response_headers = response.headers
print(response_headers)

# response_body = response.text
# print(response_body)

print("=====")
response_json = response.json()
print(response_json)
print(response_json.get("origin"))