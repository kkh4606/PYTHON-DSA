import logging
import re

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

file_handler = logging.FileHandler("debug.log")

formatter = logging.Formatter("[%(asctime)s]:%(message)s")

file_handler.setFormatter(formatter)
logger.addHandler(file_handler)


def top_3_words(text: str):

    text = re.sub(r"[#\/.]", " ", text)

    words = text.split(" ")

    output: dict = dict()

    for word in words:
        output.update({word: words.count(word)})

    sort_values = sorted(list(output.values()))
    last_three = sort_values[-1:-4:-1]
    print(last_three)


text = "e e e e DDD ddd DdD: ddd ddd aa aA Aa, bb cc cC e e e #"

print(top_3_words(text))
