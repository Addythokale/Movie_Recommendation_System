import streamlit as st
import requests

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
    st.set_page_config(page_title="Movies", layout="wide")
    st.title("Movies For YOU")

    posters = get_movie_posters()

    col_count = 5
    for i in range(0, len(posters), col_count):
        cols = st.columns(col_count)
        for j in range(col_count):
            index = i + j
            if index < len(posters):
                cols[j].image(posters[index]["poster_url"], use_column_width=True)
                cols[j].write(posters[index]["title"])


if __name__ == "__main__":
    main()
