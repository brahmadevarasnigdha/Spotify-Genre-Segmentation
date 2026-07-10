# Spotify Genre Segmentation and Music Recommendation using Machine Learning


## 📌 Project Overview

This project is a Machine Learning application that analyzes Spotify song data to discover hidden patterns and similarities among songs. It performs data preprocessing, exploratory data analysis (EDA), data visualization, K-Means clustering, and content-based music recommendation using audio features. The project demonstrates the complete workflow of a data science pipeline from raw data to actionable insights.

---

## 🎯 Objectives

- Analyze Spotify songs dataset.
- Clean and preprocess the data.
- Visualize important insights.
- Group similar songs using K-Means clustering.
- Recommend similar songs based on audio features.

---

## 📂 Dataset

- Dataset: Spotify Tracks Dataset
- Source: Kaggle
- Total Songs: 32,833
- Features: 23

---


## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- K-Means Clustering
- Cosine Similarity
---

## 📂 Project Structure

```
Spotify-Genre-Segmentation
│
├── data
│   └── spotify_songs.csv
│
├── models
│   └── kmeans_model.pkl
│
├── outputs
│   ├── graphs
│   └── results
│
├── src
│   ├── preprocessing.py
│   ├── visualization.py
│   ├── clustering.py
│   ├── recommendation.py
│   └── main.py
│
├── requirements.txt
└── README.md
```

---

## 📊 Features

### Smart Song Search

- Case-insensitive song search
- Recommends five similar songs
- Displays song name, artist, and genre
--- 

### Data Exploration

- Displays first five rows
- Dataset shape
- Column names
- Dataset information
- Statistical summary

### Data Cleaning

- Missing value detection
- Duplicate removal

### Data Visualization

- Genre Count Plot
- Popularity Histogram
- Correlation Matrix

### Machine Learning

- Feature Scaling
- K-Means Clustering
- Elbow Method
- Cluster Visualization

### Recommendation System

The user enters a song name, and the system identifies songs with similar audio characteristics using cosine similarity over numerical audio features such as danceability, energy, acousticness, tempo, and valence.

---

## 📈 Outputs Generated

### Graphs

- Genre Count
- Popularity Histogram
- Correlation Matrix
- Elbow Method
- Cluster Visualization

### Files

- Clustered Spotify Dataset (.csv)
- Trained K-Means Model (.pkl)

---

## ▶️ How to Run

Install dependencies

```bash
pip install -r requirements.txt
```

Run the project

```bash
python src/main.py
```

---

## Sample Output

```
Enter a song name:
Believer

Recommended Songs

Cry for Me

Skin

Boogie Nights

Stuck

...
```

---

## 📌 Results

- Successfully analyzed 32,833 Spotify songs.
- Performed data cleaning and preprocessing.
- Generated multiple visualizations for data analysis.
- Clustered songs into five groups using K-Means.
- Built a content-based music recommendation system.
- Saved the trained model and processed dataset for future use.

---

## Future Improvements

- Build a Streamlit Web Application
- Integrate Spotify API
- Play song previews
- Deep Learning-based Recommendation
- Deploy on Cloud

---


## 👨‍💻 Author

**Snigdha Brahmadevara**

B.Tech – Data Science

Machine Learning | Data Science | Python