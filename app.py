import streamlit as st
from recommender import recommend

st.title("🎬 Movie Recommendation System")

movie_name = st.text_input("Enter a movie you like:")

if movie_name:
    try:
        results = recommend(movie_name)
        st.write("Recommended Movies:")
        for _, row in results.iterrows():
            st.write(f"**{row['title']}** ({row['genres']})")
    except:
        st.error("Movie not found. Try another title.")
