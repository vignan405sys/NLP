import nltk
from nltk.util import ngrams
from collections import Counter

# Sample text
text = "natural language processing is fun and natural language processing is powerful"
tokens = nltk.word_tokenize(text)
bigrams = list(ngrams(tokens, 2))
bigram_counts = Counter(bigrams)
unigram_counts=Counter(tokens)
v=len(unigram_counts)
print("bigrams counts:")
print(bigram_counts)
def laplace_smoothing(W1,w2):
    bigram_count=bigram_counts[(W1,w2)]
    unigram_count=unigram_counts[W1]
    print(f"Bigram count of ('{W1}', '{w2}'):", bigram_count)
    print(f"Unigram count of '{W1}':", unigram_count)
    probability=(bigram_count+1)/(unigram_count+v)
    return probability
w1="natural"
w2="language"
probability=laplace_smoothing(w1,w2)
print("Laplace smoothing probability (language / natural):")
print(probability)