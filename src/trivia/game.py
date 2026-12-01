#!/usr/bin/env python3
from .player import Player

BOARD_SIZE = 12
CATEGORIES = ("Pop", "Science", "Sports", "Rock")
QUESTIONS_PER_CATEGORY = 50

class Game:
    def __init__(self):
        self.players = []

        self.pop_questions = self._build_questions("Pop")
        self.science_questions = self._build_questions("Science")
        self.sports_questions = self._build_questions("Sports")
        self.rock_questions = self._build_questions("Rock")
        self.current_player = 0
        self.is_getting_out_of_penalty_box = False

    @staticmethod
    def _build_questions(category):
        return ["%s Question %s" % (category, i) for i in range(QUESTIONS_PER_CATEGORY)]
    
    def is_playable(self):
        return self.how_many_players >= 2

    def add(self, player_name):
        self.players.append(Player(name=player_name))

        print(player_name + " was added")
        print("They are player number %s" % len(self.players))

        return True

    @property
    def how_many_players(self):
        return len(self.players)

    @property
    def _active_player(self):
        return self.players[self.current_player]

    def _next_player(self):
        self.current_player = (self.current_player + 1) % len(self.players)

    def _move_player(self, roll):
        player = self._active_player
        player.position = (player.position + roll) % BOARD_SIZE

    def roll(self, roll):
        player = self._active_player
        print("%s is the current player" % player.name)
        print("They have rolled a %s" % roll)

        if player.in_penalty_box:
            if roll % 2 != 0:
                self.is_getting_out_of_penalty_box = True

                print("%s is getting out of the penalty box" % player.name)
                self._move_player(roll)

                print(player.name + '\'s new location is ' + str(player.position))
                print("The category is %s" % self._current_category)
                self._ask_question()
            else:
                print("%s is not getting out of the penalty box" % player.name)
                self.is_getting_out_of_penalty_box = False
        else:
            self._move_player(roll)

            print(player.name + '\'s new location is ' + str(player.position))
            print("The category is %s" % self._current_category)
            self._ask_question()

    def _ask_question(self):
        questions_by_category = {
            "Pop": self.pop_questions,
            "Science": self.science_questions,
            "Sports": self.sports_questions,
            "Rock": self.rock_questions
        }
        print(questions_by_category[self._current_category].pop(0))

    @property
    def _current_category(self):
        return CATEGORIES[self._active_player.position % len(CATEGORIES)]

    def was_correctly_answered(self):
        player = self._active_player
        if player.in_penalty_box:
            if self.is_getting_out_of_penalty_box:
                print('Answer was correct!!!!')
                player.coins += 1
                print(player.name + \
                    ' now has ' + \
                    str(player.coins) + \
                    ' Gold Coins.')

                winner = self._did_player_win()
                self._next_player()

                return winner
            else:
                self._next_player()

                return True
        else:
            print("Answer was corrent!!!!")
            player.coins += 1
            print(player.name + \
                ' now has ' + \
                str(player.coins) + \
                ' Gold Coins.')

            winner = self._did_player_win()
            self._next_player()

            return winner

    def wrong_answer(self):
        player = self._active_player
        print('Question was incorrectly answered')
        print(player.name + " was sent to the penalty box")
        player.in_penalty_box = True

        self._next_player()
        return True

    def _did_player_win(self):
        return not (self._active_player.coins == 6)


from random import randrange

if __name__ == '__main__':
    not_a_winner = False

    game = Game()

    game.add('Chet')
    game.add('Pat')
    game.add('Sue')

    while True:
        game.roll(randrange(5) + 1)

        if randrange(9) == 7:
            not_a_winner = game.wrong_answer()
        else:
            not_a_winner = game.was_correctly_answered()

        if not not_a_winner: break
