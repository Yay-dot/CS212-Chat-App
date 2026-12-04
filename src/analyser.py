from markov import clean_words
from student_work import count_words


def top_words(path, stopwords):
    words = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            speaker, separator, text = line.partition(": ")
            if speaker == "user" and separator:
                for word in clean_words(text):
                    if word not in stopwords:
                        words.append(word)
    counts = count_words(words)
    ordered = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return ordered[:10]


def analyse_menu(history_dir, stopwords_path):
    files = sorted(history_dir.glob("session-*.txt"))
    if not files:
        print("No saved sessions yet.")
        return
    for i in range(len(files)):
        print(i + 1, files[i].name)
    selection = input("Choose a number: ").strip()
    if not selection.isdigit() or not 1 <= int(selection) <= len(files):
        print("Invalid choice.")
        return
    stopwords = set()
    if input("Ignore common words? (y/n): ").lower().strip() == "y":
        with open(stopwords_path, encoding="utf-8") as file:
            stopwords = set(file.read().split())
    for word, count in top_words(files[int(selection) - 1], stopwords):
        print(word, count)
