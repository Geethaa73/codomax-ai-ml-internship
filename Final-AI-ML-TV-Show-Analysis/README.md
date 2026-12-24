# 📺 TV Show Popularity Analysis and Audience Sentiment Analysis Using Machine Learning

## Project Overview

This project analyzes TV show ratings, streaming platform availability, and audience reviews using Python and Machine Learning.

It includes an interactive Streamlit dashboard where users can explore TV shows, compare streaming platforms, and predict the sentiment of review text.

## Objectives

- Analyze TV show ratings.
- Explore streaming platform availability.
- Identify the highest-rated TV shows.
- Perform audience sentiment analysis.
- Build an interactive dashboard.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- NLTK
- Streamlit
- Plotly
- Joblib

## Project Features

1. **Dashboard Overview:** Displays TV show statistics and top-rated shows.
2. **TV Show Explorer:** Search and explore TV show information.
3. **Sentiment Analysis:** Predict positive, negative, or neutral sentiment from review text.
4. **Platform Analysis:** Compare streaming platform availability and average IMDb ratings.

## Dataset

- TV show metadata dataset: 5,611 records.
- Audience review sample: 419 matched reviews.
- IMDb ratings and streaming platform information are used for analysis.

## Machine Learning Approach

The sentiment classification model uses:

- TF-IDF for text feature extraction.
- Logistic Regression for sentiment classification.
- Training and testing split for model evaluation.

Sentiment labels are derived from review ratings:
- 1–4: Negative
- 5–6: Neutral
- 7–10: Positive

## Model Evaluation

The experimental model achieved approximately 85.71% test accuracy.

However, the dataset is small and imbalanced, with many more positive reviews than negative and neutral reviews. The model performs less reliably on minority classes, so predictions should be treated as experimental.

## Project Structure

```text
Final-AI-ML-TV-Show-Analysis/
│
├── datasets/
├── programs/
├── models/
├── charts/
├── notes/
├── app.py
├── requirements.txt
└── README.md
```

## How to Run

1. Clone or download this repository.
2. Navigate to the project folder.
3. Install the required libraries:

```bash
pip install -r requirements.txt
```

4. Run the Streamlit application:

```bash
streamlit run app.py
```

## Limitations

- The review dataset contains only a small sample of matched reviews.
- Sentiment labels are derived from ratings rather than manually annotated.
- The sentiment classes are imbalanced.
- IMDb ratings and platform availability are used as popularity indicators; actual viewer counts and viewership data are not available.
- Demographic analysis is not included because demographic data is unavailable.

## Conclusion

This project demonstrates how Python, data analysis, and machine learning can be combined to study TV show ratings, streaming platform availability, and audience sentiment through an interactive dashboard.

---

**Final AI & ML Internship Project**