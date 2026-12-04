import re

RULES = {
    r'my name is ([a-z]+(?: [a-z]+)*)[.!]?': 'Nice to meet you, {name}.',
    r'(hi|hello|hey)[!.]?': 'Hey! How are you doing?',
    r'bye[!.]?': 'Bye! See you next time.',
    r'(thanks|thank you)[!.]?': 'You are welcome!',
    r'(who are you|what is your name)\??': 'I am ChatBuddy, your chat companion.',
    r'how are you\??': 'I am doing great! How about you?',
    r'good morning[!.]?': 'Good morning! Hope you have a great day.',
    r'help[!.]?': 'Type /help to see what I can do.'
}


def find_reply(message):
    for pattern in RULES:
        match = re.fullmatch(pattern, message.strip(), re.IGNORECASE)
        if match:
            reply = RULES[pattern]
            if '{name}' in reply:
                reply = reply.replace('{name}', match.group(1).title())
            return reply
    return None


def count_words(words):
    counts = {}
    for word in words:
        if word not in counts:
            counts[word] = 0
        counts[word] += 1
    return counts


def build_bigram_map(words):
    model = {}
    for i in range(len(words) - 2):
        key = (words[i], words[i + 1])
        if key not in model:
            model[key] = []
        model[key].append(words[i + 2])
    return model


def load_word_list(path):
    known = set()
    with open(path, encoding='utf-8') as file:
        for line in file:
            word = line.strip().lower()
            if word:
                known.add(word)
    return known


def unknown_words(words, known_words):
    unknown = []
    for word in words:
        if word not in known_words:
            unknown.append(word)
    return unknown
