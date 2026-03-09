import nltk
from nltk.corpus import wordnet as wn
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('wordnet')
nltk.download('punkt')
nltk.download('omw-1.4')

def wsd_tfidf(sentence, word):
    senses = wn.synsets(word)
    if not senses:
        return "No senses found"
    documents = [sentence] + [sense.definition() for sense in senses]
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)
    similarities = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:])
    best_index = similarities.argmax()
    return {
        "Sense": senses[best_index].name(),
        "Definition": senses[best_index].definition()
    }

sentences = {
    "deposit": "He went to the bank to withdraw money from his savings account.",
    "date": "She went on a romantic date at the coffee shop.",
    "cricket": "Cricket is the most popular sport in India.",
    "ring": "She wore a beautiful ring on her finger.",
    "light": "This bag is very light and easy to carry."
}

for word, sentence in sentences.items():
    print("Sentence:", sentence)
    print("Disambiguated Meaning:", wsd_tfidf(sentence, word))
    print("-" * 60)
