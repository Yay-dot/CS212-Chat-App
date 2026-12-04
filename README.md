# CS 212 Chat App — completed AI learning reference

This working reference follows the FINAL project handout: seven required features and a command-menu extension. Python 3.10+, no pip installs. ChatGPT also wrote the reference solutions for the reserved STUDENT WRITES functions. The course requires you to write those parts independently; this reference is for learning, not submission as your own work. Keep the earlier starter package for your own implementation.

## Start here (Windows PowerShell)
1. Extract the ZIP, open the `chat-app` folder in VS Code or Antigravity, and open a terminal in that folder.
2. Run `python --version` and `git --version`. If `python` is not recognized, try `py --version` and use `py` in the commands below. Install Python from python.org and Git from git-scm.com if missing.
3. Run `python src/demo.py` to see the working components.
4. Open `STUDENT_TASKS.md` and compare the tasks with the reference in `src/student_work.py` and `src/session.py`.
5. Run `python -m unittest discover -s tests -v`. All 19 tests passed in the reference build.
6. Run `python src/main.py` to start the complete reference app. Choose 2 for bigrams or 3 for trigrams. Change BOT_NAME in src/main.py if you want a different name.
7. Try hello, my name is Ada, hello, I feel happy, helo, a neutral message, /help, /name, /reset, bye. Run again and try /history.

## How replies are chosen
Commands → optional spelling approval → empty input → first matching rule → mood introduction + Markov fallback. Original text stays in history. /reset forgets the name without deleting chat turns. This keeps predictable replies predictable. Markov text may not make sense and is not factual AI.

## Files
`specs/` contains the constitution and three documents per feature/extension. `src/` contains Python modules; `data/` contains training and vocabulary files; `history/` contains saved local conversations; `tests/` contains unit tests. `presentation/` contains PowerPoint and speaker notes. Read `GIT_GUIDE.md` before committing, `VIVA_GUIDE.md` to prepare, and `STUDENT_TASKS.md` to finish.

## Before submission
Enter your actual name and tools in the main header. Review and adjust the proposed specs, extension decision and write-up. Run all tests and validation scenarios yourself; record actual results. The corpus is a short public-domain excerpt and the vocabulary is deliberately small; expand them if needed and document sources. Do not invent personal reflections, measurements or historical Git commits.

Final handout dates: presentation 8 or 10 December 2026; submission 10 December; final viva 11 December.
