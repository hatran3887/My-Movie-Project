"""
This module fetch movie data from omdbapi.com
"""
import os
import dotenv
import requests

dotenv.load_dotenv()
API_KEY = os.getenv("API_KEY")
REQUEST_URL = "https://www.omdbapi.com/"


def fetch_movie_info(name):
    """Fetch movie info from omdbapi.com"""
    url = f"{REQUEST_URL}?apikey={API_KEY}&t={name}"
    try:
        response = requests.get(url)
    except requests.exceptions.RequestException as e: # any connection error
        print(e)
        return {}

    data = response.json()

    if data.get('Error'): # movie not found error
        print(data['Error'])
        return {}

    name = data["Title"]
    year = data["Year"]
    rating = data["imdbRating"]
    poster_image_url = data["Poster"]
    return name, year, rating, poster_image_url
