from collections.abc import Callable
from random import randrange
from .game import Game

PLAYERS = ("Chet", "Pat", "Sue")

def roll_die() -> int:
    return randrange(5) + 1

def is_wrong_answer() -> bool:
    return randrange(9) == 7

def play(
    game: Game,
    next_roll: Callable[[], int] = roll_die,
    answers_wrong: Callable[[], bool] = is_wrong_answer,
) -> None:
    """Executa a partida até alguém chegar a seis moedas."""
    while True:
        game.roll(next_roll())
        
        if answers_wrong():
            not_a_winner = game.wrong_answer()
        else:
            not_a_winner = game.was_correctly_answered()
            
        if not not_a_winner:
            break
        
def main() -> None:
    """Ponto de entrada: partida aleatória com Chet, Pat e Sue."""
    game = Game()
    for name in PLAYERS:
        game.add(name)
    play(game)
    
if __name__ == "__main__":
    main()