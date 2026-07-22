import re


def extract_phones(text):

    return re.findall(r"\d{11}", text)
