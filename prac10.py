# Step 1: Import required libraries

import nltk
from nltk.corpus import movie_reviews
from nltk.sentiment import SentimentIntensityAnalyzer

# Step 2: Download required resources

nltk.download("movie_reviews")
nltk.download("vader_lexicon")

# Step 3: Load dataset

documents = []

for fileid in movie_reviews.fileids():

    documents.append(movie_reviews.raw(fileid))

# Step 4: Initialize sentiment analyzer

sia = SentimentIntensityAnalyzer()

# Step 5: Analyze sentiment of first 5 reviews

for i in range(5):

    scores = sia.polarity_scores(documents[i])

    # Step 6: Classify sentiment

    if scores["compound"] >= 0.05:

        sentiment = "Positive"

    elif scores["compound"] <= -0.05:

        sentiment = "Negative"

    else:

        sentiment = "Neutral"

    # Step 7: Display results

    print(f"Review {i+1} Sentiment:", sentiment)
