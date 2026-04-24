import requests
poster_cache = {}
DEFAULT_POSTER = "https://upload.wikimedia.org/wikipedia/commons/6/65/No-Image-Placeholder.svg"
def fetch_poster(movie_id):
    if movie_id in poster_cache:
        if poster_cache[movie_id] != DEFAULT_POSTER:
            return poster_cache[movie_id]

    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=196b0adc5bab78cc9368d1822ead4279"

    try:
        data = requests.get(url).json()
        poster_path = data.get('poster_path')

        if poster_path:
            poster_url = "https://image.tmdb.org/t/p/w500/" + poster_path
        else:
            poster_url = DEFAULT_POSTER

        poster_cache[movie_id] = poster_url
        return poster_url

    except:
        return DEFAULT_POSTER