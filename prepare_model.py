import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import joblib
import os
import nltk

nltk.download('stopwords')
from nltk.corpus import stopwords

# Load data
df = pd.read_csv("data/careers.csv")

# Preprocessing
def clean_text(text):
    stop_words = set(stopwords.words('english'))
    return " ".join([word.lower() for word in text.split() if word.lower() not in stop_words])

df['clean_description'] = df['description'].apply(clean_text)

# Vectorization
vectorizer = TfidfVectorizer(max_features=1000)
career_vectors = vectorizer.fit_transform(df['clean_description'])

# Save artifacts
os.makedirs("models", exist_ok=True)
joblib.dump(vectorizer, "models/tfidf_vectorizer.pkl")
joblib.dump(career_vectors, "models/career_vectors.pkl")
df.to_csv("data/careers_clean.csv", index=False)

print("Model and vectorizer saved successfully.")
