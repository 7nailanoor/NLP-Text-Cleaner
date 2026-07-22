from collections import Counter
import pandas as pd


def word_frequency(tokens):

    freq = Counter(tokens)

    df = pd.DataFrame(freq.items(), columns=["Word", "Frequency"])

    return df.sort_values(by="Frequency", ascending=False)
