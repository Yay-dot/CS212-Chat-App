# CS 212 Final Project: Chat App
# Student: [Enter your name ]

from pathlib import Path
from datetime import datetime
from student_work import RULES, find_reply, count_words, build_bigram_map, load_word_list
from markov import clean_words, build_trigram_map, generate_reply
from session import ChatSession
from spelling import confirm_corrections
from mood import mood_score, mood_reply
from commands import handle_command

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
HISTORY = ROOT / "history"
BOT_NAME = "ChatBuddy"


def choose_reply(message, session, bigrams, trigrams, mode):
    if not message.strip():
        return "Say something and I will reply."
    rule = find_reply(message)
    if rule is not None:
        if message.lower().strip() in ("hi", "hello", "hey") and session.name:
            return "Hello, " + session.name + "!"
        return rule
    score = mood_score(message)
    return mood_reply(score) + " " + generate_reply(message, bigrams, trigrams, mode)


def main():
    HISTORY.mkdir(exist_ok=True)
    if len(RULES) < 8:
        print("Complete the eight rule entries in src/student_work.py first.")
        return
    try:
        with open(DATA / "training.txt", encoding="utf-8") as file:
            words = clean_words(file.read())
        counts = count_words(words)
        bigrams = build_bigram_map(words)
        trigrams = build_trigram_map(words)
        known = load_word_list(DATA / "words.txt")
        print("Training words:", sum(counts.values()))
        print("Bigram keys:", len(bigrams), "| Trigram keys:", len(trigrams))
        setting = input("Model: 2 = bigram, 3 = trigram [2]: ").strip()
        mode = 3 if setting == "3" else 2
        session = ChatSession()
        print(BOT_NAME + ": Hey! Type /help for commands or bye to finish.")
        while True:
            message = input("You: ").strip()
            session.add_turn("user", message)
            command = handle_command(message.lower(), session, HISTORY, DATA / "stopwords.txt")
            if command is None:
                corrected = message
                if message.lower() != "bye":
                    corrected = confirm_corrections(message, known)
                reply = choose_reply(corrected, session, bigrams, trigrams, mode)
            else:
                reply = command
            print(BOT_NAME + ":", reply)
            session.add_turn("bot", reply)
            if message.lower() == "bye":
                filename = datetime.now().strftime("session-%Y-%m-%d-%H%M%S-%f.txt")
                session.save(HISTORY / filename)
                print("Saved:", filename)
                break
    except NotImplementedError as error:
        print("Student task:", error)
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended without saving. Type bye next time to save.")


if __name__ == "__main__":
    main()
