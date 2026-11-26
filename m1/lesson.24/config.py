import os

from dotenv import load_dotenv


load_dotenv()
TOKEN_OPENWEATHERMAP = os.getenv("TOKEN_WEATHER")