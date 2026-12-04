import random
from markov import clean_words

POSITIVE = {"happy", "good", "great", "excited", "love", "excellent"}
NEGATIVE = {"sad", "bad", "upset", "angry", "tired", "stressed", "worried"}
REPLIES = {
    "positive": ["That sounds great!", "I'm glad to hear that!"],
    "negative": ["That sounds difficult. Want to talk about it?", "I'm here to listen."],
    "neutral": ["Tell me more.", "I see. What else is on your mind?"]
}


def mood_score(message):
    score = 0
    for word in clean_words(message):
        if word in POSITIVE:
            score += 1
        if word in NEGATIVE:
            score -= 1
    return score


def mood_reply(score, seed=None):
    tone = "neutral"
    if score > 0:
        tone = "positive"
    elif score < 0:
        tone = "negative"
    return random.Random(seed).choice(REPLIES[tone])
