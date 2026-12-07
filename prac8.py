# Step 1: Import required libraries

import nltk
from nltk import word_tokenize, pos_tag, ne_chunk

# Step 2: Download required NLTK resources

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("averaged_perceptron_tagger_eng")
nltk.download("maxent_ne_chunker_tab")
nltk.download("words")

# Step 3: Input text

text = "Ratan Tata is the former chairman of Tata Group based in India"

# Step 4: Tokenization

tokens = word_tokenize(text)

# Step 5: POS tagging

pos_tags = pos_tag(tokens)

# Step 6: Named Entity Recognition

named_entities = ne_chunk(pos_tags)

# Step 7: Display results

print("Named Entities:")

print(named_entities)
