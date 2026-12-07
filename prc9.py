# Step 1: Import required libraries

import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

# Step 2: Download required NLTK resource

nltk.download("vader_lexicon")

# Step 3: Create sentiment analyzer object

sia = SentimentIntensityAnalyzer()

# Step 4: Input text

text = "The course content is very helpful and easy to understand"

# Step 5: Analyze sentiment

scores = sia.polarity_scores(text)

# Step 6: Display sentiment scores

print("Sentiment Scores:", scores)

# Step 7: Classify sentiment

if scores["compound"] >= 0.05:

    print("Sentiment: Positive")

elif scores["compound"] <= -0.05:

    print("Sentiment: Negative")

else:

    print("Sentiment: Neutral")
