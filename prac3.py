# Task 1: Using PorterStemmer (Root Extraction)

from nltk.stem import PorterStemmer

# Create stemmer object

stemmer = PorterStemmer()

# List of words

words = [
    "playing", "played", "plays",
    "happily", "happiness", "restarted", "unhelpful"
]

print("Word\t\tStem")
print("------------------------------")

for word in words:
    print(f"{word}\t--> {stemmer.stem(word)}")


# Task 2: Using WordNet Lemmatizer

import nltk

nltk.download("wordnet")
nltk.download("omw-1.4")

from nltk.stem import WordNetLemmatizer

# Create lemmatizer object

lemmatizer = WordNetLemmatizer()

# Sample words with their grammatical categories

words = [
    ("running", "v"),
    ("studies", "n"),
    ("better", "a"),
    ("mice", "n"),
    ("children", "n")
]

print("\nWord\t\tLemma")
print("------------------------------")

for word, pos in words:
    print(f"{word}\t--> {lemmatizer.lemmatize(word, pos=pos)}")


# Task 3: Identifying Prefixes and Suffixes

words = [
    "unhappy", "redoing", "kindness",
    "players", "misunderstand"
]

prefixes = ("un", "re", "mis")
suffixes = ("ing", "ness", "ers")

for word in words:

    # Identify prefix
    prefix = next(
        (p for p in prefixes if word.startswith(p)),
        ""
    )

    # Identify suffix
    suffix = next(
        (s for s in suffixes if word.endswith(s)),
        ""
    )

    # Extract approximate root
    start = len(prefix)
    end = len(word) - len(suffix) if suffix else len(word)

    root = word[start:end]

    if not prefix:
        prefix = "-"

    if not suffix:
        suffix = "-"

    print(
        f"{word} --> Prefix: {prefix}, "
        f"Root: {root}, Suffix: {suffix}"
    )
