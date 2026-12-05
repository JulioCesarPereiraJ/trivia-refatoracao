import unittest
from contextlib import redirect_stdout
from io import StringIO

from tests.helpers import new_game, quiet


class TestMovement(unittest.TestCase):
    def test_roll_moves_player_forward(self):
        game = new_game("Ana", "Bia")
        with quiet():
            game.roll(4)
        self.assertEqual(game.players[0].position, 4)

    def test_board_wraps_after_position_eleven(self):
        game = new_game("Ana", "Bia")
        game.players[0].position = 10
        with quiet():
            game.roll(3)
        self.assertEqual(game.players[0].position, 1)

    def test_landing_exactly_on_twelve_returns_to_start(self):
        game = new_game("Ana", "Bia")
        game.players[0].position = 8
        with quiet():
            game.roll(4)
        self.assertEqual(game.players[0].position, 0)

    def test_roll_consumes_one_question_of_the_landing_category(self):
        game = new_game("Ana", "Bia")
        with quiet():
            game.roll(4)  # casa 4 = Pop
        self.assertEqual(len(game.pop_questions), 49)
        self.assertEqual(len(game.science_questions), 50)

    def test_roll_output(self):
        game = new_game("Ana", "Bia")
        captured = StringIO()
        with redirect_stdout(captured):
            game.roll(4)
        self.assertEqual(captured.getvalue().splitlines(), [
            "Ana is the current player",
            "They have rolled a 4",
            "Ana's new location is 4",
            "The category is Pop",
            "Pop Question 0",
        ])
