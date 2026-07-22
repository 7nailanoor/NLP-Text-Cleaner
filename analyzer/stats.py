from nltk.tokenize import sent_tokenize


def get_text_stats(text):

    words = text.split()

    stats = {
        "Word Count": len(words),
        "Character Count": len(text),
        "Sentence Count": len(sent_tokenize(text)),
        "Vocabulary Size": len(set(words)),
    }

    return stats
