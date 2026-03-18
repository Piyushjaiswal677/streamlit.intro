import pickle
import streamlit as st
import pandas as pd
import requests

# ---------------- FETCH POSTER ---------------- #
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
    
    try:
        data = requests.get(url).json()
        poster_path = data.get("poster_path")

        if poster_path:
            # Correct TMDB image URL
            return "https://image.tmdb.org/t/p/w500/" + poster_path
        else:
            return "https://via.placeholder.com/300x450?text=No+Image"
    except:
        return "https://via.placeholder.com/300x450?text=Error"


# ---------------- RECOMMEND FUNCTION ---------------- #
def recommend(movie_name):
    index = movies[movies['title'] == movie_name].index[0]

    distances = sorted(
        list(enumerate(similarity[index])),
        key=lambda x: x[1],
        reverse=True
    )

    recommended_names = []
    recommended_posters = []

    for i in distances[1:6]:
        movie_id = movies.iloc[i[0]].movie_id

        recommended_names.append(movies.iloc[i[0]].title)
        recommended_posters.append(fetch_poster(movie_id))

    return recommended_names, recommended_posters


# ---------------- STREAMLIT UI ---------------- #
st.title("🎬 Movie Recommender System")

# Load data
movies_dict = pickle.load(open('model/mo_dict.pkl', 'rb'))
similarity = pickle.load(open('model/similarity.pkl', 'rb'))

movies = pd.DataFrame(movies_dict)

# Dropdown
selected_movie = st.selectbox(
    "Select a movie",
    movies['title'].values
)

# Button
if st.button("Recommend"):
    names, posters = recommend(selected_movie)

    col1, col2, col3, col4, col5 = st.columns(5)

    cols = [col1, col2, col3, col4, col5]

    for i in range(5):
        with cols[i]:
            st.image(posters[i])
            st.caption(names[i])