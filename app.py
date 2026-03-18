import pickle
import streamlit as st
import pandas as pd
import requests

# def fetch_poster(movie_id):
#     url = "https://api.themoviedb.org/3/movie/{}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US".format(movie_id)
#     data = requests.get(url)
#     data = data.json()
#     poster_path = data['poster_path']
#     full_path = "https://image.tmdb.org/t/p/w500/" + poster_path

#     return full_path
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"

    try:
        # ✅ Add timeout (VERY IMPORTANT)
        response = requests.get(url, timeout=(3, 7))  # (connect, read)
        data = response.json()

        poster_path = data.get("poster_path")

        if poster_path:
            return "https://image.tmdb.org/t/p/w500/" + poster_path
        else:
            return "https://via.placeholder.com/300x450?text=No+Image"

    # ✅ Handle timeout error
    except requests.exceptions.ConnectTimeout:
        return "https://via.placeholder.com/300x450?text=Timeout"

    # ✅ Handle any request error
    except requests.exceptions.RequestException:
        return "https://via.placeholder.com/300x450?text=Error"
# --------------------------------------------------
# def recommend(movie):
#def recommend(movie_name):
def recommend(movie_name, movies, similarity):  
    #index = movies[movies['title'] == movie].index[0]
    index = movie[movie['title'] == movie_name].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    movie_names = []
    movie_posters = []
    for i in distances[1:6]:
        # fetch the movie poster
        movie_id = movies.iloc[i[0]].movie_id
        movie_posters.append(fetch_poster(movie_id))
        movie_names.append(movies.iloc[i[0]].title)
        

    return movie_names,movie_posters


st.header('Movie Recommender System')
#movies = pickle.load(open('model/movie_dict.pkl','rb'))
moviess = pickle.load(open('model/mo_dict.pkl','rb'))
similarity = pickle.load(open('model/similarity.pkl','rb'))

movie = pd.DataFrame(moviess)


selected_movie_name = st.selectbox(
    "Type or select a movie from the dropdown",
    movie["title"].values
)

if st.button('Recommend'):
    movie_names, movie_posters = recommend(selected_movie_name, movie, similarity)
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.text(movie_names[0])
        st.image(movie_posters[0])
    with col2:
        st.text(movie_names[1])
        st.image(movie_posters[1])

    with col3:
        st.text(movie_names[2])
        st.image(movie_posters[2])
    with col4:
        st.text(movie_names[3])
        st.image(movie_posters[3])
    with col5:
        st.text(movie_names[4])
        st.image(movie_posters[4])




