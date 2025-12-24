import streamlit as st
import pickle

# Load data
movies_lists = pickle.load(open("movies.pkl", "rb"))   # KEEP AS DATAFRAME
similarity = pickle.load(open("similarity.pkl", "rb"))

def recomendation(movie):
    movie_index = movies_lists[movies_lists['title'] == movie].index[0]
    distance = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distance)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    for i in movies_list:
        recommended_movies.append(movies_lists.iloc[i[0]]['title'])

    return recommended_movies


st.title("Movies Recommendation System")

# Use title column ONLY for selectbox
option = st.selectbox(
    "Select a Movie to Get Recommendation",
    movies_lists['title'].values
)

if st.button("Recommend"):
    st.write("-----------Recommended Movies-----------")
    data = recomendation(option)
    for i in data:
        st.write(i)
