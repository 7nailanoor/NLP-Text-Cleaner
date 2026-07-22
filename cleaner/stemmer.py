from nltk.stem import PorterStemmer

stemmer = PorterStemmer()


def stem_words(words):

    return [stemmer.stem(word) for word in words]
