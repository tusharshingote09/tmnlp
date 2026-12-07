# Step 1: Import required libraries

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
from collections import defaultdict
import string

# Step 2: Download required NLTK resources

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")

# Step 3: Input text

text = """
Text mining is an important field of data science.
It involves extracting useful information from large amounts of text data.
Text summarization helps in reducing the length of documents.
It makes information easier to understand and analyze.
"""

# Step 4: Sentence tokenization

sentences = sent_tokenize(text)

# Step 5: Word tokenization

words = word_tokenize(text.lower())

# Step 6: Remove stopwords and punctuation

stop_words = set(stopwords.words("english"))

filtered_words = [
    word for word in words
    if word not in stop_words
    and word not in string.punctuation
]

# Step 7: Calculate word frequency

word_freq = defaultdict(int)

for word in filtered_words:
    word_freq[word] += 1

# Step 8: Score sentences

sentence_scores = defaultdict(int)

for sentence in sentences:

    for word in word_tokenize(sentence.lower()):

        if word in word_freq:
            sentence_scores[sentence] += word_freq[word]

# Step 9: Select top sentences

summary_sentences = sorted(
    sentence_scores,
    key=sentence_scores.get,
    reverse=True
)[:2]

# Step 10: Display summary

print("Original Text:\n", text)

print("\nSummarized Text:\n")

for sentence in summary_sentences:
    print(sentence)
