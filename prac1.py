# Using spaCy

import spacy
import string
import re

# Load spaCy English model
nlp = spacy.load("en_core_web_sm")

print("SpaCy model loaded successfully")

# 1. Tokenization
text = "I love programming."
doc = nlp(text)

tokens = [token.text for token in doc]
print("Tokens:", tokens)

# 2. Lowercase
text = "I Love Programming."
print("Lowercase:", text.lower())

# 3. Removing Punctuation
text = "Hello, world!!!"

cleaned = "".join(
    [ch for ch in text if ch not in string.punctuation]
)

print("Without Punctuation:", cleaned)

# 4. Stop-word Removal
text = "The striped bats are hanging on their feet for the best."

doc = nlp(text.lower())

tokens = [
    token.text for token in doc
    if not token.is_stop
]

print("Without Stopwords:", tokens)

# 5. Lemmatization
doc = nlp(text.lower())

lemmas = [
    token.lemma_ for token in doc
    if not token.is_stop and not token.is_punct
]

print("Lemmas:", lemmas)

# 6. Final Preprocessed Pipeline Example

text = "The striped bats are hanging on their feet for the best."

doc = nlp(text.lower())

lemmas = [
    token.lemma_ for token in doc
    if not token.is_stop and not token.is_punct
]

print("Final Preprocessed Text:", lemmas)


# Using NLTK

import nltk
from nltk.corpus import stopwords

# 7. Removing Stopwords
nltk.download("stopwords")

words = ["this", "is", "a", "book"]

stop_words = set(stopwords.words("english"))

filtered = [
    w for w in words
    if w not in stop_words
]

print("Filtered Words:", filtered)

# 8. Stemming
from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

words = ["playing", "played", "plays"]

print("Stemmed Words:", [stemmer.stem(w) for w in words])

# 9. Lemmatization
from nltk.stem import WordNetLemmatizer

nltk.download("wordnet")
nltk.download("omw-1.4")

lemmatizer = WordNetLemmatizer()

words = ["playing", "better", "cats"]

lemmas = [lemmatizer.lemmatize(w) for w in words]

print("Lemmas:", lemmas)

# 10. Removing Numbers and Special Characters

text = "I have 2 cats & 3 dogs."

cleaned = re.sub(r"[^a-zA-Z]", " ", text)

print("Cleaned Text:", cleaned)
