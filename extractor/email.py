import re


def extract_emails(text):

    return re.findall(r"\S+@\S+", text)
