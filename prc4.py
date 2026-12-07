# Step 1: Import required libraries

import nltk
from nltk.util import ngrams
from collections import Counter

# Step 2: Download tokenizer resources

nltk.download("punkt")
nltk.download("punkt_tab")

# Step 3: Input text

text = "Text mining is the process of extracting useful information from text data"

# Step 4: Convert text to lowercase and tokenize

tokens = nltk.word_tokenize(text.lower())

# Step 5: Generate N-grams

unigrams = ngrams(tokens, 1)
bigrams = ngrams(tokens, 2)
trigrams = ngrams(tokens, 3)

# Step 6: Count frequency of N-grams

unigram_freq = Counter(unigrams)
bigram_freq = Counter(bigrams)
trigram_freq = Counter(trigrams)

# Step 7: Display results

print("Unigrams:")

for k, v in unigram_freq.items():
    print(k, ":", v)

print("\nBigrams:")

for k, v in bigram_freq.items():
    print(k, ":", v)

print("\nTrigrams:")

for k, v in trigram_freq.items():
    print(k, ":", v)
