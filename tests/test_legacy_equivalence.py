import random
import runpy
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from trivia.main import main

LEGACY = Path(__file__).resolve().parent.parent / "legacy" / "trivia.py"
SEEDS = range(200)

def run_legacy():
    runpy.run_path(str(LEGACY), run_name="__main__")

def capture(seed, runner):
    random.seed(seed)
    captured = StringIO()
    with redirect_stdout(captured):
        runner()
    return captured.getvalue()

class TestLegacyEquivalence(unittest.TestCase):
    def test_same_output_for_many_seeds(self):
        for seed in SEEDS:
            with self.subTest(seed=seed):
                self.assertEqual(capture(seed, main), capture(seed, run_legacy))