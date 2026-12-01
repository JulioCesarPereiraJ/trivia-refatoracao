"""Golden master: a saída da partida deve ser idêntica à do legado.

Os dados e as respostas vêm de reference/randomSeq.txt e a saída esperada
de reference/result.txt.
"""
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from trivia.game import Game

REFERENCE = Path(__file__).resolve().parent.parent / "reference"
WRONG_ANSWER = 7


def load_sequences():
    """Lê as sequências '1-6' (dados) e '0-9' (respostas) de randomSeq.txt."""
    sequences, current = {}, None
    text = (REFERENCE / "randomSeq.txt").read_text(encoding="utf-8")
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if "," in line:
            sequences[current] = [int(v) for v in line.split(",") if v.strip()]
        else:
            current = line
    return sequences["1-6"], sequences["0-9"]


def play_scripted_game(rolls, answers):
    game = Game()
    for name in ("Chet", "Pat", "Sue"):
        game.add(name)
    for roll, answer in zip(rolls, answers):
        game.roll(roll)
        if answer == WRONG_ANSWER:
            not_a_winner = game.wrong_answer()
        else:
            not_a_winner = game.was_correctly_answered()
        if not not_a_winner:
            break


class TestGoldenMaster(unittest.TestCase):
    def test_output_matches_reference(self):
        rolls, answers = load_sequences()
        captured = StringIO()
        with redirect_stdout(captured):
            play_scripted_game(rolls, answers)
        expected = (REFERENCE / "result.txt").read_text(encoding="utf-8")
        self.assertEqual(captured.getvalue().splitlines(), expected.splitlines())
