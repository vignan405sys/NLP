import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords

nltk.download('punkt')
nltk.download('stopwords')

text = "Hello! NLTK is a great library for NLP. Let's learn it."

# a) Tokenization

# Sentence Tokenization
sentences = sent_tokenize(text)
print("Sentences:", sentences)

# Word Tokenization
words = word_tokenize(text)
print("Words:", words)

# b) Stop Word Removal
tokens = word_tokenize(text)
stop_words = set(stopwords.words('english'))
filtered_tokens = []
for word in tokens:
    if word.lower() not in stop_words and word.isalnum():
        filtered_tokens.append(word)
print("Filtered Words:", filtered_tokens)
