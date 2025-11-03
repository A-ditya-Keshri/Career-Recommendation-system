Here is a complete `README.md` file for your project. You can copy and paste this directly into a new file named `README.md` in your project's root directory.

-----

````markdown
# 🤖 AI-Powered Career Recommendation System

This project is an AI-powered career recommendation system built with Python and Streamlit. It suggests suitable career paths to a user based on their skills, interests, and qualifications.

The core logic uses **Natural Language Processing (NLP)** to match user input against a list of career descriptions. It does this by:
1.  Converting all text data into numerical vectors using **TF-IDF (Term Frequency-Inverse Document Frequency)**.
2.  Calculating the **Cosine Similarity** between the user's input vector and all career vectors to find the best matches.

## 🛠️ Technology Stack

* **Language:** Python
* **Web Framework:** Streamlit
* **ML/NLP:** Scikit-learn (`sklearn`), NLTK
* **Data Handling:** Pandas
* **Model Persistence:** Joblib

## 🚀 Getting Started

Follow these instructions to set up and run the project on a new computer.

### 1. Clone the Repository

First, clone the project from GitHub and navigate into the directory:

```bash
git clone [https://github.com/A-ditya-Keshri/Career-Recommendation-system.git](https://github.com/A-ditya-Keshri/Career-Recommendation-system.git)
cd Career-Recommendation-system
````

### 2\. Create and Activate a Virtual Environment

It is highly recommended to use a virtual environment to manage project dependencies.

```bash
# Create the virtual environment
python -m venv venv

# Activate the environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

You will see `(venv)` at the beginning of your terminal prompt when it is active.

### 3\. Install Required Libraries

Install all the necessary Python packages listed in `requirements.txt`:

```bash
# Ensure your virtual environment is active
pip install -r requirements.txt
```

### 4\. Download NLTK Data

The project requires the `stopwords` corpus from NLTK for text cleaning.

```bash
# Download the 'stopwords' corpus
python -c "import nltk; nltk.download('stopwords')"
```

### 5\. Prepare Models and Data

Before running the app, you must run the `prepare_model.py` script. This is a **one-time setup** that:

  * Reads the raw `data/careers.csv` file.
  * Cleans the text and trains the TF-IDF vectorizer.
  * Saves the final `careers_clean.csv`, `tfidf_vectorizer.pkl`, and `career_vectors.pkl` files that the main app needs.

Run the script from your terminal:

```bash
python prepare_model.py
```

### 6\. Run the Streamlit App

You are now ready to run the application\!

```bash
# Make sure your (venv) is still active
python -m streamlit run streamlit_app.py
```

Your web browser will automatically open, and you can now interact with the Career Recommendation System.

```
```
