import pickle
import pandas as pd

from fetch_posters import fetch_poster

def recommend(movie):
    movie_dict = pickle.load(open('data/movie_dict.pkl', 'rb'))
    movies = pd.DataFrame(movie_dict)
    similarity = pickle.load(open('data/similarity.pkl', 'rb'))
    movie_index = movies[movies['title'] == movie].index[0]  # To get index of the given movie name

    distances = similarity[movie_index]  # Find the distance of movie to other data points using cosine_similarity

    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]  # To get top 5 movie index

    recommended_movies = []
    recommended_posters = []

    for i in movies_list:

        recommended_movies.append(movies.iloc[i[0]].title)  # To get the movie names at the top indexes

        # fetch posters of recommended movies
        movie_id = movies.iloc[i[0]].movie_id
        recommended_posters.append(fetch_poster(movie_id))

    return recommended_movies,recommended_posters