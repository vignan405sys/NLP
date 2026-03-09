import nltk
# nltk.download("averaged_perceptron_tagger")
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

ps = PorterStemmer()
sentence = "Running runners run easily and running is fun"
words = word_tokenize(sentence)

# Stemming
for word in words:
    print(word, "->", ps.stem(word))

# POS Tagging
pos_tags = nltk.pos_tag(words)
for word, tag in pos_tags:
    print(word, "->", tag)
