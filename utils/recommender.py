import pandas as pd
import joblib
from sklearn.metrics.pairwise import cosine_similarity
from nltk.corpus import stopwords

stop_words = set(stopwords.words('english'))

def clean_text(text):
    return " ".join([word.lower() for word in text.split() if word.lower() not in stop_words])

def load_assets():
    df = pd.read_csv("data/careers_clean.csv")
    vectorizer = joblib.load("models/tfidf_vectorizer.pkl")
    career_vectors = joblib.load("models/career_vectors.pkl")
    return df, vectorizer, career_vectors

def recommend_careers(user_input, vectorizer, career_vectors, df, top_n=5):
    user_vec = vectorizer.transform([user_input])
    similarity_scores = cosine_similarity(user_vec, career_vectors).flatten()
    top_indices = similarity_scores.argsort()[-top_n:][::-1]
    return df.iloc[top_indices][['title', 'description']]
