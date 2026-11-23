import requests


# url = "https://httpbin.org/status/404"
url = "https://httpbin.org/redirect/1"
# url = "https://httpbin.org/status/500"

# response = requests.get(url, allow_redirects=False)
response = requests.get(url)

print(response)

status_code = response.status_code
print(status_code)
status_reason = response.reason
print(status_reason)

print(response.ok)


request_url = response.request.url
print(request_url)

# if response:
# if response.ok:
# if response.status_code == 200:
#     response_json = response.json()
#     print(response_json)
#     print(response_json.get("origin"))