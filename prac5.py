# Step 1: Import required libraries

import nltk

# Step 2: Download necessary NLTK resources

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("averaged_perceptron_tagger_eng")

# Step 3: Input text

text = "Text mining is an important technique in data science"

# Step 4: Tokenize the text

tokens = nltk.word_tokenize(text)

# Step 5: Apply POS tagging

pos_tags = nltk.pos_tag(tokens)

# Step 6: Display results

print("Part-of-Speech Tagged Output:")

for word, tag in pos_tags:
    print(f"{word} -> {tag}")
