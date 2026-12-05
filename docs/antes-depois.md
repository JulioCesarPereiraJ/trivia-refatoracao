# Comparação antes e depois

## 1. Resumo

O Trivia legado (`legacy/trivia.py`, 165 linhas em um único arquivo) foi refatorado em três módulos (`game.py`, `player.py` e `main.py`) com 37 testes automatizados. A saída do jogo continua idêntica à do legado: o teste de equivalência compara as duas versões em 200 sementes aleatórias. A única mudança de comportamento é intencional: o sexto jogador deixou de causar `IndexError`.

## 2. Métricas

Medidas com `radon` (`python -m radon cc <alvo> -s -a`).

| Indicador | Legado | Refatorado |
|---|---|---|
| Arquivos de produção | 1 | 3 (`game`, `player`, `main`) |
| Linhas de código-fonte (SLOC) | 127 | 119 (84 + 7 + 28) |
| Complexidade ciclomática máxima | 10 (`_current_category`) | 4 (`was_correctly_answered` e `play`) |
| Complexidade ciclomática média | 3,25 | 1,55 |
| Listas paralelas de jogador | 4 | 0 |
| Cópias da troca de turno | 4 | 1 (`_next_player`) |
| `if` encadeados de categoria | 9 | 0 |
| Testes automatizados | 0 | 37 |
| Jogadores suportados | até 5 (o 6º dá `IndexError`) | 6 ou mais |

Observação: o índice de manutenibilidade do `radon` classifica os dois na faixa A (31,73 no legado e 42,26 no `game.py` refatorado). Como o arquivo é pequeno, o índice não captura a duplicação nem a mistura de responsabilidades, por isso a análise se apoia na complexidade e na estrutura. O total de linhas quase não muda: o ganho está na complexidade, na duplicação e na separação de responsabilidades.

## 3. Comparativos Antes e Depois

### 3.1 Estado do jogador: listas paralelas viram `Player` (PR #7)

**Antes** (`legacy/trivia.py`):

```python
    def __init__(self):
        self.players = []
        self.places = [0] * 6
        self.purses = [0] * 6
        self.in_penalty_box = [0] * 6

    def add(self, player_name):
        self.players.append(player_name)
        self.places[self.how_many_players] = 0
        self.purses[self.how_many_players] = 0
        self.in_penalty_box[self.how_many_players] = False
```

**Depois** (`src/trivia/player.py` e `Game.add`):

```python
@dataclass
class Player:
    """Dados de um participante."""

    name: str
    position: int = 0
    coins: int = 0
    in_penalty_box: bool = False


# Game.add
    def add(self, player_name: str) -> bool:
        """Cadastra um jogador. Sempre devolve True (contrato do legado)."""
        self.players.append(Player(name=player_name))
```

Nome, posição, moedas e penalidade ficavam em quatro listas ligadas apenas pelo mesmo índice, com tamanho fixo de 6. Isso causava o `IndexError` no sexto jogador. Com a dataclass `Player`, os dados de cada participante ficam juntos e o limite desaparece.

### 3.2 Troca de turno (PR #9)

**Antes** (esse trecho se repetia 4 vezes):

```python
                self.current_player += 1
                if self.current_player == len(self.players): self.current_player = 0
```

**Depois**:

```python
    def _next_player(self) -> None:
        self.current_player = (self.current_player + 1) % len(self.players)
```

A regra de avançar para o próximo jogador, voltando ao primeiro depois do último, passa a ter uma única definição. O módulo (`%`) substitui o teste manual de fim da lista.

### 3.3 Categoria da pergunta (PR #9)

**Antes**:

```python
    @property
    def _current_category(self):
        if self.places[self.current_player] == 0: return 'Pop'
        if self.places[self.current_player] == 4: return 'Pop'
        if self.places[self.current_player] == 8: return 'Pop'
        if self.places[self.current_player] == 1: return 'Science'
        if self.places[self.current_player] == 5: return 'Science'
        if self.places[self.current_player] == 9: return 'Science'
        if self.places[self.current_player] == 2: return 'Sports'
        if self.places[self.current_player] == 6: return 'Sports'
        if self.places[self.current_player] == 10: return 'Sports'
        return 'Rock'
```

**Depois**:

```python
    @property
    def _current_category(self) -> str:
        return CATEGORIES[self._active_player.position % len(CATEGORIES)]
```

Nove comparações encadeadas viram uma consulta a uma tupla de categorias. As casas 0, 4 e 8 são Pop, as 1, 5 e 9 são Science, as 2, 6 e 10 são Sports e as demais são Rock, o que equivale a `posição % 4`. O teste das 12 casas do tabuleiro prova que o resultado é o mesmo.

### 3.4 `roll()` (PR #10)

**Antes** (31 linhas, com o bloco de mover e perguntar duplicado):

```python
    def roll(self, roll):
        print("%s is the current player" % self.players[self.current_player])
        print("They have rolled a %s" % roll)

        if self.in_penalty_box[self.current_player]:
            if roll % 2 != 0:
                self.is_getting_out_of_penalty_box = True

                print("%s is getting out of the penalty box" % self.players[self.current_player])
                self.places[self.current_player] = self.places[self.current_player] + roll
                if self.places[self.current_player] > 11:
                    self.places[self.current_player] = self.places[self.current_player] - 12

                print(self.players[self.current_player] + \
                            '\'s new location is ' + \
                            str(self.places[self.current_player]))
                print("The category is %s" % self._current_category)
                self._ask_question()
            else:
                print("%s is not getting out of the penalty box" % self.players[self.current_player])
                self.is_getting_out_of_penalty_box = False
        else:
            self.places[self.current_player] = self.places[self.current_player] + roll
            if self.places[self.current_player] > 11:
                self.places[self.current_player] = self.places[self.current_player] - 12

            print(self.players[self.current_player] + \
                        '\'s new location is ' + \
                        str(self.places[self.current_player]))
            print("The category is %s" % self._current_category)
            self._ask_question()
```

**Depois**:

```python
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
```

O caso do jogador que não sai da penalidade encerra cedo com `return` (guard clause). O restante do turno, que aparecia duas vezes, passa a aparecer uma só.

### 3.5 `was_correctly_answered()` (PR #10)

**Antes** (36 linhas, com três ramos quase iguais):

```python
    def was_correctly_answered(self):
        if self.in_penalty_box[self.current_player]:
            if self.is_getting_out_of_penalty_box:
                print('Answer was correct!!!!')
                self.purses[self.current_player] += 1
                print(self.players[self.current_player] + \
                    ' now has ' + \
                    str(self.purses[self.current_player]) + \
                    ' Gold Coins.')

                winner = self._did_player_win()
                self.current_player += 1
                if self.current_player == len(self.players): self.current_player = 0

                return winner
            else:
                self.current_player += 1
                if self.current_player == len(self.players): self.current_player = 0
                return True



        else:

            print("Answer was corrent!!!!")
            self.purses[self.current_player] += 1
            print(self.players[self.current_player] + \
                ' now has ' + \
                str(self.purses[self.current_player]) + \
                ' Gold Coins.')

            winner = self._did_player_win()
            self.current_player += 1
            if self.current_player == len(self.players): self.current_player = 0

            return winner
```

**Depois**:

```python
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
```

O jogador preso que não saiu retorna logo. A pontuação passa a existir uma só vez, em vez de repetida em cada ramo. A grafia "corrent" foi mantida de propósito, pois faz parte do golden master. A verificação de vitória, que devolvia o inverso do que o nome dizia (`_did_player_win`), virou `_game_continues`:

```python
    def _did_player_win(self):
        return not (self.purses[self.current_player] == 6)
# depois
    def _game_continues(self) -> bool:
        return self._active_player.coins != COINS_TO_WIN```

## 4. Testes

- **37 testes automatizados** (`python -m unittest discover -s tests -t . -v`).
- **Golden master:** uma partida roteirizada deve gerar saída idêntica a `reference/result.txt`.
- **Testes de regras:** resposta correta e errada, caixa de penalidade, vitória e rodízio de turnos.
- **Equivalência com o legado:** o ponto de entrada refatorado e o `legacy/trivia.py` imprimem exatamente o mesmo em 200 sementes.
- **Integração contínua:** o GitHub Actions executa a suíte a cada Pull Request.

## 5. Como reproduzir

```bash
# Testes
python -m unittest discover -s tests -t . -v

# Mesma semente, mesma saída
python -c "import random,runpy; random.seed(42); runpy.run_path('legacy/trivia.py', run_name='__main__')" > a.txt
PYTHONPATH=src python -c "import random; from trivia.main import main; random.seed(42); main()" > b.txt
diff a.txt b.txt && echo "Saídas idênticas"

# Métricas
python -m radon cc legacy/trivia.py -s -a
python -m radon cc src/trivia -s -a
```
