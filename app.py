import streamlit as st
import pandas as pd
import nltk
import sklearn
import pickle
import joblib

st.title("Movie Recommender System")

with open('movie.pkl', 'rb') as m:
    movies = pickle.load(m)

similarities = joblib.load("similarity.joblib")

movie=movies['title'].values

def recommennd(name_movie):

    movie_index=movies[movies['title']==movie].index[0]

    recommenndations=similarities[movie_index]

    movie_list=sorted(enumerate(recommenndations),reverse=True,key=lambda x:x[1])[1:6]

    recommennded_movies=[]

    for i in movie_list:
        recommennded_movies.append(movies.iloc[i[0]].title)
        
    return recommennded_movies

name_movie=st.selectbox("Enter the name of the movie you like", movie)

if st.button("Recommend"):
    st.write("Recommended Movies:")

    for i in recommennd(name_movie):
        st.write(i)