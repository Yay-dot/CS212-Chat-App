import re
import string
from difflib import get_close_matches
from markov import clean_words
from student_work import unknown_words


def suggestions(message, known_words):
    results = {}
    for word in unknown_words(clean_words(message), known_words):
        matches = get_close_matches(word, sorted(known_words), n=1, cutoff=0)
        if matches:
            results[word] = matches[0]
    return results


def confirm_corrections(message, known_words):
    approved = {}
    for word, suggestion in suggestions(message, known_words).items():
        answer = input("Spelling: " + word + " -> " + suggestion + "? (y/n): ")
        if answer.strip().lower() == "y":
            approved[word] = suggestion
    punctuation = string.punctuation + "‘’“”"
    result = []
    for token in re.split(r"(\s+)", message):
        core = token.strip(punctuation)
        if core.lower() in approved:
            replacement = approved[core.lower()]
            if core[0].isupper():
                replacement = replacement.capitalize()
            token = token.replace(core, replacement, 1)
        result.append(token)
    return "".join(result)
