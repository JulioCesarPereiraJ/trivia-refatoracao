#!/usr/bin/env python3
from .player import Player

BOARD_SIZE = 12
CATEGORIES = ("Pop", "Science", "Sports", "Rock")
QUESTIONS_PER_CATEGORY = 50
COINS_TO_WIN = 6

class Game:
    """Partida de Trivia: jogadores, turnos, perguntas, penalidade e vitória."""

    def __init__(self) -> None:
        self.players: list[Player] = []

        self.pop_questions: list[str] = self._build_questions("Pop")
        self.science_questions: list[str] = self._build_questions("Science")
        self.sports_questions: list[str] = self._build_questions("Sports")
        self.rock_questions: list[str] = self._build_questions("Rock")
        self.current_player: int = 0
        self.is_getting_out_of_penalty_box: bool = False

    @staticmethod
    def _build_questions(category: str) -> list[str]:
        return ["%s Question %s" % (category, i) for i in range(QUESTIONS_PER_CATEGORY)]
    
    def is_playable(self) -> bool:
        """A partida precisa de pelo menos dois jogadores."""
        return self.how_many_players >= 2

    def add(self, player_name: str) -> bool:
        """Cadastra um jogador. Sempre devolve True (contrato do legado)."""
        self.players.append(Player(name=player_name))

        print(player_name + " was added")
        print("They are player number %s" % len(self.players))

        return True

    @property
    def how_many_players(self) -> int:
        return len(self.players)

    @property
    def _active_player(self) -> Player:
        return self.players[self.current_player]

    def _next_player(self) -> None:
        self.current_player = (self.current_player + 1) % len(self.players)

    def _move_player(self, roll: int) -> None:
        player = self._active_player
        player.position = (player.position + roll) % BOARD_SIZE

    def roll(self, roll: int) -> None:
        """Joga o dado para o jogador da vez: sai da penalidade (ímpar), move e pergunta."""
        player = self._active_player
        print("%s is the current player" % player.name)
        print("They have rolled a %s" % roll)

        if player.in_penalty_box:
            if roll % 2 == 0:
                print("%s is not getting out of the penalty box" % player.name)
                self.is_getting_out_of_penalty_box = False
                return

            self.is_getting_out_of_penalty_box = True
            print("%s is getting out of the penalty box" % player.name)
        
        self._move_player(roll)
        print(player.name + '\'s new location is ' + str(player.position))
        print("The category is %s" % self._current_category)
        self._ask_question()
        
    def _ask_question(self) -> None:
        questions_by_category = {
            "Pop": self.pop_questions,
            "Science": self.science_questions,
            "Sports": self.sports_questions,
            "Rock": self.rock_questions
        }
        print(questions_by_category[self._current_category].pop(0))

    @property
    def _current_category(self) -> str:
        return CATEGORIES[self._active_player.position % len(CATEGORIES)]

    def was_correctly_answered(self) -> bool:
        """Resposta correta. Devolve True se a partida continua e False se alguém venceu."""
        player = self._active_player
        
        if player.in_penalty_box and not self.is_getting_out_of_penalty_box:
            self._next_player()
            return True

        if player.in_penalty_box:
            print('Answer was correct!!!!')
        else:
            print("Answer was corrent!!!!")
            
        player.coins += 1
        print(player.name + ' now has ' + str(player.coins) + ' Gold Coins.')
        
        game_continues = self._game_continues()
        self._next_player()
        return game_continues

    def wrong_answer(self) -> bool:
        """Resposta errada: o jogador vai para a penalidade. Devolve sempre True."""
        player = self._active_player
        print('Question was incorrectly answered')
        print(player.name + " was sent to the penalty box")
        player.in_penalty_box = True

        self._next_player()
        return True

    def _game_continues(self) -> bool:
        return self._active_player.coins != COINS_TO_WIN