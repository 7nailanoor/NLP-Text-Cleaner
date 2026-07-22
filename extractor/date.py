import re


def extract_dates(text):

    return re.findall(r"\d{1,2}/\d{1,2}/\d{4}", text)
