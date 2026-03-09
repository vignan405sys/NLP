import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer
# nltk.download('punkt')
# nltk.download('wordnet')

sentence = "The boys are running faster and eating apples."
words = word_tokenize(sentence)

stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()

print("Morphological Analysis:")
for word in words:
    stem = stemmer.stem(word)
    lemma = lemmatizer.lemmatize(word)
    print(f"{word} -> {stem} (stem), {lemma} (lemma)")
