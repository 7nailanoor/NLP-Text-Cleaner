import re
import string
from nltk.corpus import stopwords

STOPWORDS = set(stopwords.words("english"))


def clean_text(text):

    text = text.lower()

    text = re.sub(r"http\S+", "", text)

    text = re.sub(r"\S+@\S+", "", text)

    text = re.sub(r"\d+", "", text)

    text = text.translate(str.maketrans("", "", string.punctuation))

    text = " ".join(text.split())

    words = []

    for word in text.split():
        if word not in STOPWORDS:
            words.append(word)

    return " ".join(words)
