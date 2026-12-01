# Arquitetura atual (legado)

Código original: `legacy/trivia.py`

- **Quantidade de linhas:** 165;
- **Estrutura:** Um único arquivo;
- **Tecnologia utilizada:** Python 3.

## Componentes 
| Elemento | Linhas | Responsabilidade |
|----------|--------|------------------|
| `Game` | 3-143 | Estado da partida, jogadoresperguntas, turnos, penalidade, pontuação e vitória |
| bloco `__main__` | 146-165 | Cria o jogo, adiciona Chet/Pat/Sue e simula a partida com `randrange` |

## Estado do jogador
Nome, posição, moedas e penalidade ficam em quatro listas paralelas
(`players`, `places`, `purses`, `in_penalty_box` relacionadas pelo mesmo índice.  

## Fluxo de um turno

`roll()` -> (se em penalidade: dado ímpar sai, par fica) -> move no tabuleiro de 12 casas -> define a categoria -> `_ask_question()` -> `was_correctly_answered()` ou `wrong_answer()` -> passa a vez.

## Saída
 
Toda a saída é feita por `print()` dentro das regras. `reference/result.txt` guarda a saída esperada (golden master) para as sequências de `reference/randomSeq.txt`.