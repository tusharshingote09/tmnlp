# Step 1: Import required libraries

import nltk
from nltk import word_tokenize, pos_tag, RegexpParser

# Step 2: Download required NLTK resources

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("averaged_perceptron_tagger_eng")

# Step 3: Input text

text = "The quick brown fox jumps over the lazy dog"

# Step 4: Tokenize the text

tokens = word_tokenize(text)

# Step 5: Apply POS tagging

pos_tags = pos_tag(tokens)

print("POS Tagged Words:")
print(pos_tags)

# Step 6: Define chunk grammar (Noun Phrase)

grammar = "NP: {<DT>?<JJ.*>*<NN.*>+}"

# Step 7: Create chunk parser

chunk_parser = RegexpParser(grammar)

# Step 8: Apply chunking

chunked_output = chunk_parser.parse(pos_tags)

# Step 9: Display chunked result

print("\nChunked Output:")
print(chunked_output)
