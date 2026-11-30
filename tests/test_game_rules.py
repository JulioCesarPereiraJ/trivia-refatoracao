import unittest
from contextlib import redirect_stdout
from io import StringIO

from tests.helpers import new_game, quiet


class TestCorrectAnswer(unittest.TestCase):
    def test_correct_answer_awards_one_coin(self):
        game = new_game("Ana", "Bia")
        with quiet():
            game.was_correctly_answered()
        self.assertEqual(game.purses[0], 1)

    def test_correct_answer_advances_turn(self):
        game = new_game("Ana", "Bia")
        with quiet():
            game.was_correctly_answered()
        self.assertEqual(game.current_player, 1)

    def test_correct_answer_means_game_continues(self):
        game = new_game("Ana", "Bia")
        with quiet():
            result = game.was_correctly_answered()
        self.assertTrue(result)

    def test_correct_answer_output(self):
        game = new_game("Ana", "Bia")
        captured = StringIO()
        with redirect_stdout(captured):
            game.was_correctly_answered()
        # "corrent" é a grafia do legado e faz parte do golden master.
        self.assertEqual(captured.getvalue().splitlines(), [
            "Answer was corrent!!!!",
            "Ana now has 1 Gold Coins.",
        ])


class TestWrongAnswer(unittest.TestCase):
    def test_wrong_answer_sends_player_to_penalty_box(self):
        game = new_game("Ana", "Bia")
        with quiet():
            game.wrong_answer()
        self.assertTrue(game.in_penalty_box[0])
        self.assertFalse(game.in_penalty_box[1])

    def test_wrong_answer_advances_turn(self):
        game = new_game("Ana", "Bia")
        with quiet():
            game.wrong_answer()
        self.assertEqual(game.current_player, 1)

    def test_wrong_answer_means_game_continues(self):
        game = new_game("Ana", "Bia")
        with quiet():
            result = game.wrong_answer()
        self.assertTrue(result)

    def test_wrong_answer_output(self):
        game = new_game("Ana", "Bia")
        captured = StringIO()
        with redirect_stdout(captured):
            game.wrong_answer()
        self.assertEqual(captured.getvalue().splitlines(), [
            "Question was incorrectly answered",
            "Ana was sent to the penalty box",
        ])
