import re


class ChatSession:
    def __init__(self):
        self.transcript = []
        self.name = ""

    def add_turn(self, speaker, text):
        self.transcript.append((speaker, text))
        if speaker == "user":
            if text.strip().lower() == "/reset":
                self.name = ""
            match = re.fullmatch(r"my name is ([a-z]+(?: [a-z]+)*)[.!]?", text.strip(), re.IGNORECASE)
            if match:
                self.name = match.group(1).title()

    # AI-written reference for the two STUDENT WRITES methods.
    def save(self, path):
        with open(path, "w", encoding="utf-8") as file:
            for speaker, text in self.transcript:
                file.write(speaker + ": " + text + "\n")

    def load(self, path):
        self.transcript = []
        self.name = ""
        with open(path, encoding="utf-8") as file:
            for line in file:
                speaker, separator, text = line.rstrip("\n").partition(": ")
                if separator and speaker in ("user", "bot"):
                    self.add_turn(speaker, text)
