import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.probability import FreqDist
from nltk.corpus import stopwords
from nltk import pos_tag

nltk.download('punkt')
nltk.download('wordnet')
nltk.download('averaged_perceptron_tagger')
nltk.download('stopwords')

def word_analysis(text):
    # Tokenization
    tokens = word_tokenize(text)
    print("Tokens:", tokens)

    # Removing stopwords
    stop_words = set(stopwords.words('english'))
    filtered_tokens = [w for w in tokens if w.lower() not in stop_words]
    print("Filtered Tokens:", filtered_tokens)

    # Stemming
    stemmer = PorterStemmer()
    stemmed_words = [stemmer.stem(w) for w in filtered_tokens]
    print("Stemmed Words:", stemmed_words)

    # Lemmatization
    lemmatizer = WordNetLemmatizer()
    lemmatized_words = [lemmatizer.lemmatize(w) for w in filtered_tokens]
    print("Lemmatized Words:", lemmatized_words)

    # POS Tagging
    pos_tags = pos_tag(filtered_tokens)
    print("POS Tags:", pos_tags)

    # Frequency Distribution
    freq_dist = FreqDist(filtered_tokens)
    print("Most Common Words:", freq_dist.most_common(5))

text = """Natural Language Processing (NLP) is a fascinating field of
Artificial Intelligence. It helps computers understand human
language, whether written or spoken. With the rise of machine
learning, NLP techniques have become more powerful and widely
used in applications like chatbots, translation, and sentiment
analysis."""

word_analysis(text)
