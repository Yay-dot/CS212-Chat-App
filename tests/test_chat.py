import sys
import unittest
import tempfile
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from student_work import RULES, find_reply, count_words, build_bigram_map, load_word_list, unknown_words
from markov import clean_words, build_trigram_map, generate_reply
from mood import mood_score, mood_reply, REPLIES
from session import ChatSession
from spelling import suggestions, confirm_corrections
from analyser import top_words
from commands import handle_command
from main import choose_reply


class GeneratedComponents(unittest.TestCase):
    def test_clean_words(self):
        self.assertEqual(clean_words('Hello, WORLD!'), ['hello', 'world'])

    def test_trigram(self):
        self.assertEqual(build_trigram_map('a b c d'.split()), {('a','b','c'): ['d']})

    def test_seed_and_length(self):
        bigrams = {('a','b'): ['a'], ('b','a'): ['b']}
        first = generate_reply('a b', bigrams, {}, 2, 7)
        self.assertEqual(len(first.split()), 15)
        self.assertEqual(first, generate_reply('a b', bigrams, {}, 2, 7))
        self.assertTrue(first.startswith('a b'))

    def test_trigram_fallback(self):
        bigrams = {('b','c'): ['d'], ('c','d'): ['e']}
        trigrams = {('a','b','c'): ['d']}
        self.assertEqual(generate_reply('a b c', bigrams, trigrams, 3, 7), 'a b c d e')

    def test_empty_corpus(self):
        self.assertEqual(generate_reply('hi', {}, {}, 2), 'I need more training text.')

    def test_mood(self):
        self.assertEqual(mood_score('happy good sad'), 1)
        self.assertEqual(mood_score('sad'), -1)
        self.assertEqual(mood_score('happy sad'), 0)
        for score, tone in [(1,'positive'),(-1,'negative'),(0,'neutral')]:
            self.assertIn(mood_reply(score, 7), REPLIES[tone])

    def test_session_memory(self):
        session = ChatSession()
        session.add_turn('user','my name is Ada')
        session.add_turn('bot','Hello Ada')
        self.assertEqual(session.name, 'Ada')
        self.assertEqual(len(session.transcript), 2)

    def test_commands(self):
        s = ChatSession()
        self.assertIn('/history', handle_command('/help',s,None,None))
        self.assertIn("don't know", handle_command('/name',s,None,None))
        s.add_turn('user','my name is Ada')
        self.assertEqual(handle_command('/name',s,None,None),'Your name is Ada.')
        self.assertIn('Unknown',handle_command('/oops',s,None,None))
        self.assertIsNone(handle_command('hello',s,None,None))
        with tempfile.TemporaryDirectory() as folder:
            output = StringIO()
            with redirect_stdout(output):
                handle_command('/history',s,Path(folder),None)
            self.assertIn('No saved sessions',output.getvalue())

    def test_correction_confirmation(self):
        with patch('spelling.suggestions', return_value={'helo': 'hello'}):
            with patch('builtins.input', return_value='y'):
                self.assertEqual(confirm_corrections('Helo!', {'hello'}), 'Hello!')
            with patch('builtins.input', return_value='n'):
                self.assertEqual(confirm_corrections('Helo!', {'hello'}), 'Helo!')
            with patch('builtins.input', return_value=''):
                self.assertEqual(confirm_corrections('Helo!', {'hello'}), 'Helo!')

    def test_combined_reply(self):
        with patch('main.find_reply', return_value=None):
            with patch('main.generate_reply', return_value='story words'):
                for message, tone in [('happy','positive'),('sad','negative'),('happy sad','neutral')]:
                    result = choose_reply(message, ChatSession(), {}, {}, 2)
                    self.assertTrue(result.endswith(' story words'))
                    self.assertIn(result[:-12], REPLIES[tone])
        with patch('main.find_reply', return_value='Hi!'):
            self.assertEqual(choose_reply('hello', ChatSession(), {}, {}, 2), 'Hi!')

    def test_reset(self):
        session = ChatSession()
        session.add_turn('user', 'my name is Ada')
        session.add_turn('user', '/reset')
        self.assertEqual(session.name, '')
        self.assertEqual(len(session.transcript), 2)
        self.assertIn('/reset', handle_command('/help', session, None, None))
        self.assertIn('forgotten', handle_command('/reset', session, None, None))

    def test_empty_message(self):
        self.assertEqual(choose_reply('',ChatSession(),{},{},2),'Say something and I will reply.')


class StudentCompletion(unittest.TestCase):
    def test_rule_table(self):
        self.assertGreaterEqual(len(RULES),8)

    def test_rule_matching(self):
        self.assertEqual(find_reply('my name is Ada'),'Nice to meet you, Ada.')
        self.assertIsNotNone(find_reply('HELLO'))
        self.assertIsNotNone(find_reply('bye'))
        self.assertIsNone(find_reply('zzzzzzzzzz'))

    def test_counts(self):
        self.assertEqual(count_words(['a','b','a']),{'a':2,'b':1})

    def test_bigram(self):
        model = build_bigram_map('a b c a b d'.split())
        self.assertEqual(model[('a','b')], ['c','d'])
        self.assertEqual(build_bigram_map(['a','b']),{})

    def test_save_load(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/'test.txt'
            session = ChatSession()
            session.add_turn('user','my name is Ada')
            session.add_turn('bot','Hello: Ada')
            session.save(path)
            self.assertEqual(path.read_text(encoding='utf-8').splitlines(),['user: my name is Ada','bot: Hello: Ada'])
            loaded = ChatSession()
            loaded.load(path)
            self.assertEqual(loaded.transcript,session.transcript)
            self.assertEqual(loaded.name,'Ada')

    def test_word_list(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/'words.txt'
            path.write_text('HELLO\nhelp\n\n',encoding='utf-8')
            known = load_word_list(path)
            self.assertEqual(known,{'hello','help'})
            self.assertEqual(unknown_words(['hello','helo'],known),['helo'])
            self.assertEqual(suggestions('helo',known),{'helo':'hello'})

    def test_history(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/'test.txt'
            path.write_text('user: hello hello friend\nbot: hello\n',encoding='utf-8')
            self.assertEqual(top_words(path,set()),[('hello',2),('friend',1)])
            self.assertEqual(top_words(path,{'hello'}),[('friend',1)])

if __name__ == '__main__':
    unittest.main()
