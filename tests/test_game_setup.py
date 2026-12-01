import unittest
from contextlib import redirect_stdout
from io import StringIO

from tests.helpers import new_game, quiet
from trivia.game import Game


class TestGameSetup(unittest.TestCase):
    def test_add_registers_player_name(self):
        game = new_game("Ana")
        self.assertEqual(game.players[0].name, "Ana")

    def test_add_returns_true(self):
        game = Game()
        with quiet():
            self.assertTrue(game.add("Ana"))

    def test_add_announces_the_player(self):
        game = Game()
        captured = StringIO()
        with redirect_stdout(captured):
            game.add("Ana")
        self.assertEqual(
            captured.getvalue().splitlines(),
            ["Ana was added", "They are player number 1"],
        )

    def test_how_many_players_counts_registered_players(self):
        self.assertEqual(new_game("Ana", "Bia", "Caio").how_many_players, 3)

    def test_six_players_can_be_added(self):
        # O legado lançava IndexError no 6º jogador (listas de tamanho 6).
        self.assertEqual(new_game("A", "B", "C", "D", "E", "F").how_many_players, 6)

    def test_one_player_is_not_enough(self):
        self.assertFalse(new_game("Ana").is_playable())

    def test_two_players_can_play(self):
        self.assertTrue(new_game("Ana", "Bia").is_playable())

    def test_each_category_starts_with_fifty_questions(self):
        game = Game()
        for deck in (game.pop_questions, game.science_questions,
                     game.sports_questions, game.rock_questions):
            self.assertEqual(len(deck), 50)

    def test_questions_are_numbered_from_zero(self):
        game = Game()
        self.assertEqual(game.pop_questions[0], "Pop Question 0")
        self.assertEqual(game.rock_questions[49], "Rock Question 49")
