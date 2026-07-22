from nltk.stem import WordNetLemmatizer

lemmatizer = WordNetLemmatizer()


def lemmatize_words(words):

    return [lemmatizer.lemmatize(word) for word in words]
