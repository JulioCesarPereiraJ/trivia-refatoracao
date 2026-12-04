import unittest
from contextlib import redirect_stdout
from io import StringIO

from tests.helpers import new_game, quiet


class TestCorrectAnswer(unittest.TestCase):
    def test_correct_answer_awards_one_coin(self):
        game = new_game("Ana", "Bia")
        with quiet():
            game.was_correctly_answered()
        self.assertEqual(game.players[0].coins, 1)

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
        self.assertTrue(game.players[0].in_penalty_box)
        self.assertFalse(game.players[1].in_penalty_box)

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


class TestPenaltyBox(unittest.TestCase):
    def setUp(self):
        self.game = new_game("Ana", "Bia")
        self.game.players[0].in_penalty_box = True

    def test_even_roll_keeps_player_in_penalty_box(self):
        with quiet():
            self.game.roll(2)
        self.assertFalse(self.game.is_getting_out_of_penalty_box)
        self.assertEqual(self.game.players[0].position, 0)

    def test_even_roll_asks_no_question(self):
        with quiet():
            self.game.roll(2)
        self.assertEqual(len(self.game.pop_questions), 50)

    def test_odd_roll_lets_player_leave_and_move(self):
        with quiet():
            self.game.roll(1)
        self.assertTrue(self.game.is_getting_out_of_penalty_box)
        self.assertEqual(self.game.players[0].position, 1)

    def test_correct_answer_after_even_roll_gives_no_coin(self):
        with quiet():
            self.game.roll(2)
            result = self.game.was_correctly_answered()
        self.assertTrue(result)
        self.assertEqual(self.game.players[0].coins, 0)
        self.assertEqual(self.game.current_player, 1)

    def test_correct_answer_after_odd_roll_gives_coin(self):
        with quiet():
            self.game.roll(1)
            self.game.was_correctly_answered()
        self.assertEqual(self.game.players[0].coins, 1)
        self.assertEqual(self.game.current_player, 1)

    def test_exit_message_uses_correct_spelling(self):
        with quiet():
            self.game.roll(1)
        captured = StringIO()
        with redirect_stdout(captured):
            self.game.was_correctly_answered()
        # No legado, esta mensagem é "correct" e a do turno normal é "corrent".
        self.assertEqual(captured.getvalue().splitlines()[0], "Answer was correct!!!!")

    def test_player_stays_flagged_after_leaving_penalty_box(self):
        # Comportamento do legado: a flag nunca é limpa. Documentado, não alterado.
        with quiet():
            self.game.roll(1)
            self.game.was_correctly_answered()
        self.assertTrue(self.game.players[0].in_penalty_box)


class TestWinning(unittest.TestCase):
    def test_sixth_coin_ends_the_game(self):
        game = new_game("Ana", "Bia")
        game.players[0].coins = 5 # definir DEPOIS de add()
        with quiet():
            result = game.was_correctly_answered()
        self.assertFalse(result)

    def test_fifth_coin_does_not_end_the_game(self):
        game = new_game("Ana", "Bia")
        game.players[0].coins = 4
        with quiet():
            result = game.was_correctly_answered()
        self.assertTrue(result)

    def test_turn_still_advances_when_someone_wins(self):
        game = new_game("Ana", "Bia")
        game.players[0].coins = 5
        with quiet():
            game.was_correctly_answered()
        self.assertEqual(game.current_player, 1)


class TestTurnRotation(unittest.TestCase):
    def test_turn_returns_to_first_player_after_wrong_answers(self):
        game = new_game("Ana", "Bia", "Caio")
        with quiet():
            for _ in range(3):
                game.wrong_answer()
        self.assertEqual(game.current_player, 0)

    def test_turn_returns_to_first_player_after_correct_answers(self):
        game = new_game("Ana", "Bia", "Caio")
        with quiet():
            for _ in range(3):
                game.was_correctly_answered()
        self.assertEqual(game.current_player, 0)
