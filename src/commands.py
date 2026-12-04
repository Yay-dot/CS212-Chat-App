from analyser import analyse_menu


def handle_command(message, session, history_dir, stopwords_path):
    if message == "/help":
        return "Commands: /help, /history, /reset, /name, bye"
    if message == "/name":
        return "Your name is " + session.name + "." if session.name else "I don't know your name yet."
    if message == "/reset":
        session.name = ""
        return "I have forgotten your name. Your chat history is still here."
    if message == "/history":
        analyse_menu(history_dir, stopwords_path)
        return "History analysis finished."
    if message.startswith("/"):
        return "Unknown command. Type /help."
    return None
