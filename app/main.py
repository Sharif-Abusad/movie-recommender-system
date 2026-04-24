import streamlit as st
import pandas as pd
import pickle
from recommender import recommend

st.title("Movie Recommendation System")

movie_dict = pickle.load(open('data/movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movie_dict)

selected_movie_name = st.selectbox("Select a Movie to recommend",movies['title'].values)

if st.button("Recommend"):
    names, posters = recommend(selected_movie_name)
    # for i in names:
    #     st.write(i)

    col1,col2,col3,col4,col5 = st.columns(5)
    with col1:
        st.write(names[0])
        st.image(posters[0])

    with col2:
        st.write(names[1])
        st.image(posters[1])

    with col3:
        st.write(names[2])
        st.image(posters[2])

    with col4:
        st.write(names[3])
        st.image(posters[3])

    with col5:
        st.write(names[4])
        st.image(posters[4])