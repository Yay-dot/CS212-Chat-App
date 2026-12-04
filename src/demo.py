from markov import generate_reply, build_trigram_map
from mood import mood_score, mood_reply
from session import ChatSession
from commands import handle_command
from pathlib import Path

words = "i like to study i like to read i like to study".split()
bigrams = {("i", "like"): ["to"], ("like", "to"): ["study", "read"],
           ("to", "study"): ["i"], ("study", "i"): ["like"],
           ("to", "read"): ["i"], ("read", "i"): ["like"]}
trigrams = build_trigram_map(words)
print("Bigram example:", generate_reply("i like", bigrams, trigrams, 2, 7))
print("Trigram example:", generate_reply("i like to", bigrams, trigrams, 3, 7))
for message in ["happy good", "sad", "happy sad"]:
    score = mood_score(message)
    print(message, "->", score, mood_reply(score, 7))
session = ChatSession()
session.add_turn("user", "my name is Ada")
print("Memory:", session.name)
print("Extension:", handle_command("/help", session, Path("history"), Path("data/stopwords.txt")))
