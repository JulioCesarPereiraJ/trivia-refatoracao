from random import randrange
from .game import Game

PLAYERS = ("Chet", "Pat", "Sue")

def roll_die():
    return randrange(5) + 1

def is_wrong_answer():
    return randrange(9) == 7

def play(game, next_roll=roll_die, answers_wrong=is_wrong_answer):
    while True:
        game.roll(next_roll())
        
        if answers_wrong():
            not_a_winner = game.wrong_answer()
        else:
            not_a_winner = game.was_correctly_answered()
            
        if not not_a_winner:
            break
        
def main():
    game = Game()
    for name in PLAYERS:
        game.add(name)
    play(game)
    
if __name__ == "__main__":
    main()