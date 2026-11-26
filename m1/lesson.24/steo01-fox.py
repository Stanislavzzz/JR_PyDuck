import requests


def get_fox_image():

    url = "https://randomfox.ca/floof"

    response = requests.get(url)

    if response.ok:
        data = response.json()
        image = data.get("image")
        return image

    return None

if __name__ == '__main__':
    g = get_fox_image()
    print(g)