from nltk.stem import PorterStemmer

# Create stemmer object
ps = PorterStemmer()

words = ["running", "fishing", "played", "gaming", "better"]
stemmed_words = [ps.stem(word) for word in words]

print("Original -> Stemmed")
print("-" * 20)
for orig, stemmed in zip(words, stemmed_words):
    print(f"{orig:10} -> {stemmed}")
