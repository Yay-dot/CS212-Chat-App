import random
import string
from student_work import build_bigram_map

REPLY_LENGTH = 15


def clean_words(text):
    words = []
    for word in text.lower().split():
        word = word.strip(string.punctuation + "‘’“”")
        if word:
            words.append(word)
    return words


def build_trigram_map(words):
    model = {}
    for i in range(len(words) - 3):
        key = (words[i], words[i + 1], words[i + 2])
        if key not in model:
            model[key] = []
        model[key].append(words[i + 3])
    return model


def generate_reply(message, bigrams, trigrams, mode=2, seed=None):
    if not bigrams:
        return "I need more training text."
    rng = random.Random(seed)
    words = clean_words(message)
    model = bigrams
    if mode == 3 and trigrams:
        model = trigrams
    size = 3 if mode == 3 and trigrams else 2
    start = None
    for i in range(len(words) - size + 1):
        key = tuple(words[i:i + size])
        if key in model:
            start = key
            break
    # If there is no matching trigram, try a matching bigram.
    if start is None and size == 3:
        for i in range(len(words) - 1):
            key = tuple(words[i:i + 2])
            if key in bigrams:
                start = key
                break
    if start is None:
        start = rng.choice(list(model))
    result = list(start)
    while len(result) < REPLY_LENGTH:
        choices = []
        if mode == 3 and len(result) >= 3:
            choices = trigrams.get(tuple(result[-3:]), [])
        if not choices:
            choices = bigrams.get(tuple(result[-2:]), [])
        if not choices:
            break
        result.append(rng.choice(choices))
    return " ".join(result)
