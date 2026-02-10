import nltk

# Download required resources (runs once, safe to keep)
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)

from nltk.tokenize import word_tokenize

text = "tokenization using genai"
tokens = word_tokenize(text)

print("length of tokens:", len(tokens))
print("num of tokens:", tokens)
