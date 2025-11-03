import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
from utils.recommender import clean_text, load_assets, recommend_careers

st.set_page_config(page_title="Career Path Recommender", layout="centered")
st.title("🔍 AI-Powered Career Path Recommender")

df, vectorizer, career_vectors = load_assets()

with st.form("career_form"):
    skills = st.text_area("🛠️ Your Skills", placeholder="e.g., Python, problem solving, data analysis")
    interests = st.text_area("💡 Your Interests", placeholder="e.g., machine learning, creativity, health tech")
    qualifications = st.text_input("🎓 Your Qualifications", placeholder="e.g., B.Sc. in Computer Science")
    submitted = st.form_submit_button("Get Recommendations")

    if submitted:
        combined_input = clean_text(skills + " " + interests + " " + qualifications)
        recommendations = recommend_careers(combined_input, vectorizer, career_vectors, df)

        st.subheader("🔗 Recommended Careers for You:")
        for i, row in recommendations.iterrows():
            st.markdown(f"### {row['title']}")
            st.markdown(row['description'])
            st.markdown("---")
