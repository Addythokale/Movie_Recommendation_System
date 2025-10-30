import streamlit as slt
from streamlit_option_menu import option_menu
import pandas as pd
import pickle
import requests
import json
from streamlit_lottie import st_lottie
from st_functions import slt_button, load_css
from PIL import Image


selected = option_menu(
    menu_title=None,
    options=["Home", "Recommender System", "Genre"], #required
    icons=["house", "camera-reels", "film"], #optional
    menu_icon="cast", #optional
    default_index=0, #optional
    orientation="horizontal",)
if selected == "Home":
    def load_lotieeurl(url: str):
        r = requests.get(url)
        if r.status_code != 200:
            return None
        return r.json()


    # lotiee = load_lotieefile("a1.json")
    anime = load_lotieeurl("https://assets4.lottiefiles.com/packages/lf20_itjl9rou.json")

    st_lottie(anime, key="hello")
    TMDB_API_KEY = "c20567f7bf410eec6120bcc81da8f156"
    def get_movie_posters():
        url = f"https://api.themoviedb.org/3/movie/popular?api_key={TMDB_API_KEY}"
        response = requests.get(url)
        data = response.json()
        posters = []
        for movie in data["results"]:
            if movie["poster_path"]:
                poster_url = f"https://image.tmdb.org/t/p/w500/{movie['poster_path']}"
                posters.append({"title": movie["title"], "poster_url": poster_url})
        return posters


    def main():
        # st.set_page_config(page_title="Movies", layout="wide")
        slt.header("Movies For YOU")

        posters = get_movie_posters()

        col_count = 5
        for i in range(0, len(posters), col_count):
            cols = slt.columns(col_count)
            for j in range(col_count):
                index = i + j
                if index < len(posters):
                    cols[j].image(posters[index]["poster_url"], use_column_width=True)
                    cols[j].write(posters[index]["title"])


    if __name__ == "__main__":
        main()
if selected == "Recommender System":
    def creds_entered():
        if slt.session_state["user"].strip() == "Addy" and slt.session_state["passwd"].strip() == "1234":
            slt.session_state["authenticated"] = True

        else:
            slt.session_state["authenticated"] = False
            if not slt.session_state["passwd"]:
                slt.warning("Please enter password.")

            elif not slt.session_state["user"]:
                slt.warning("Please enter username.")

            else:
                slt.error("Invalid Username/Password face_with_raised_eyebrow: ")


    def authenticate_user():
        if "authenticated" not in slt.session_state:
            slt.text_input(label="Username:", value="", key="user", on_change=creds_entered)
            slt.text_input(label="Password :", value="", key="passwd", type="password", on_change=creds_entered)
            return False
        else:
            if slt.session_state["authenticated"]:
                return True

            else:
                slt.text_input(label="Username:", value="", key="user", on_change=creds_entered)
                slt.text_input(label="Password", value="", key="passwd", type="password", on_change=creds_entered)
                return False


    if authenticate_user():
        def load_lotieeurl(url: str):
            r = requests.get(url)
            if r.status_code != 200:
                return None
            return r.json()


        # lotiee = load_lotieefile("a1.json")
        anime = load_lotieeurl("https://assets6.lottiefiles.com/private_files/lf30_F6EtR7.json")

        st_lottie(anime, key="hello")


        # SYSTEM CODE
        def fetch_poster(movie_id):
            response = requests.get(
                'https://api.themoviedb.org/3/movie/{}?api_key=c20567f7bf410eec6120bcc81da8f156&language=en-US'.format(
                    movie_id))
            data = response.json()
            return "https://image.tmdb.org/t/p/w500/" + data['poster_path']


        def recommend(movie):
            movie_index = movies[movies['title'] == movie].index[0]
            distances = similarity[movie_index]
            movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

            recommended_movies = []
            recommended_movies_poster = []
            for i in movies_list:
                movie_id = movies.iloc[i[0]].movie_id
                recommended_movies.append(movies.iloc[i[0]].title)
                recommended_movies_poster.append(fetch_poster(movie_id))
            return recommended_movies, recommended_movies_poster


        movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
        movies = pd.DataFrame(movies_dict)

        similarity = pickle.load(open('similarity1.pkl', 'rb'))
        # slt.sidebar.title("Movie Recommender System")
        # slt.header("MoviesHub4u.love")
        slt.title("Movie Recommender System")
        # movies['title'].insert(0,"Select")

        selected_movie_name = slt.selectbox(
            'Which Movie Do You Want Select?',
            movies['title'].values)

        if slt.button('Recommend'):
            names, posters = recommend(selected_movie_name)
            col1, col2, col3, col4, col5 = slt.columns(5)
            with col1:
                slt.image(posters[0])
                slt.text(names[0])
            with col2:
                slt.image(posters[1])
                slt.text(names[1])
            with col3:
                slt.image(posters[2])
                slt.text(names[2])
            with col4:
                slt.image(posters[3])
                slt.text(names[3])
            with col5:
                slt.image(posters[4])
                slt.text(names[4])

if selected == "Genre":
    load_css()

    col1, col2, col3 = slt.columns(3)
    col2.image(Image.open('img.png'))
    icon_size = 10

    slt_button('youtube', 'https://bollyflix.cool/movies/bollywood/', 'BollyWood', icon_size)
    slt_button('youtube', 'https://bollyflix.cool/movies/hollywood/', 'HollyWood', icon_size)
    slt_button('youtube', 'https://bollyflix.cool/movies/south-hindi-dubbed/', 'South Hindi-Dubbed', icon_size)
    slt_button('youtube', 'https://bollyflix.cool/web-series/', 'Web Series', icon_size)
    slt_button('youtube', 'https://bollyflix.cool/movies/dual-audio-movies/', 'Dual Audio', icon_size)
    slt_button('youtube', 'https://bollyflix.cool/tv-shows/', 'TV Shows', icon_size)
    slt_button('youtube', 'https://bollyflix.cool/web-series/netflix/', 'Netflix', icon_size)








    slt.caption("Designed by Addy & Bharat")