import unittest

from tests.helpers import new_game

EXPECTED = [
    "Pop", "Science", "Sports", "Rock",
    "Pop", "Science", "Sports", "Rock",
    "Pop", "Science", "Sports", "Rock",
]


class TestCategories(unittest.TestCase):
    def test_category_for_each_board_position(self):
        game = new_game("Ana")
        for position, category in enumerate(EXPECTED):
            with self.subTest(position=position):
                game.players[0].position = position
                self.assertEqual(game._current_category, category)
