import nltk
# nltk.download('punkt')
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

ps = PorterStemmer()
sentence = "Running runners run easily and running is fun"
words = word_tokenize(sentence)

for word in words:
    print(word, "->", ps.stem(word))
