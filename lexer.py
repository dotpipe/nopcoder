import re


def tokenize(text):
    text = text.lower()

    tokens = re.findall(r"\w+|∈|¬|→|\(|\)", text)
    return token
