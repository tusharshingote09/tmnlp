# Import required library

from nltk.stem import PorterStemmer

# Create Porter Stemmer object

stemmer = PorterStemmer()

# List of words

words = [
    "playing", "played", "plays", "player",
    "studies", "studying", "organization", "organized"
]

# Apply Stemming

print("Stemming Examples:")

for word in words:
    print(f"{word} --> {stemmer.stem(word)}")


# Lemmatization

import nltk
from nltk.stem import WordNetLemmatizer

# Download required resources

nltk.download("wordnet")
nltk.download("omw-1.4")

# Create lemmatizer object

lemmatizer = WordNetLemmatizer()

# Sample words

words = [
    "cats", "cactuses", "foci",
    "bases", "dogs", "running", "ran"
]

print("\nLemmatization Examples:")

for word in words:
    print(f"{word} --> {lemmatizer.lemmatize(word)}")


# Lemmatization with POS tagging

print("\nLemmatization with POS Tagging Examples:")

print(
    "running (verb) -->",
    lemmatizer.lemmatize("running", pos="v")
)

print(
    "ran (verb) -->",
    lemmatizer.lemmatize("ran", pos="v")
)


# Additional Stemming Examples

from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

words = ["running", "runs", "runner", "studies", "studying"]

print("\nAdditional Stemming Examples:")

print([stemmer.stem(w) for w in words])
