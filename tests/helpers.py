from contextlib import redirect_stdout
from io import StringIO

from trivia.game import Game


def quiet():
    """Silencia os print() do jogo durante um teste."""
    return redirect_stdout(StringIO())


def new_game(*names):
    """Cria um Game já com os jogadores informados."""
    game = Game()
    with quiet():
        for name in names:
            game.add(name)
    return game
