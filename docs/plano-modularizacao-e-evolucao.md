# Plano de modularização e evolução

## 1. Modularização (feita neste projeto)

| Antes | Depois | Ganho |
|---|---|---|
| 1 arquivo com tudo | `player.py`, `game.py`, `main.py` | Cada módulo muda por um único motivo |
| 4 listas paralelas | dataclass `Player` | Sem dependência de índice; some o `IndexError` do 6º jogador |
| 9 `if` de categoria | `CATEGORIES[position % 4]` | Regra em 1 linha |
| 4 blocos de troca de turno | `_next_player()` | Uma só definição |
| Execução dentro do módulo de regras | `main.py` com `play()` injetável | Partida testável sem aleatoriedade |

## 2. Atualização tecnológica

- Python 3.12, `dataclasses`, type hints e docstrings.
- GitHub Actions rodando `unittest` em cada PR.
- Próximos passos: `pyproject.toml` (instalação com `pip install -e .`), `ruff` (estilo) e `mypy` (tipos).

## 3. Evolução futura

1. Separar apresentação das regras: `Game` emitiria eventos e um `ConsolePresenter` faria o `print`.
2. Extrair `QuestionDeck` para ler perguntas de arquivo ou banco.
3. Mover `is_getting_out_of_penalty_box` para dentro de `Player`.
4. Trocar `True`/`False` de `was_correctly_answered()` por um retorno com nome claro.
5. Mensagens em um catálogo único (corrigir "corrent" junto com `reference/result.txt`).
6. Quebra de monolito e migração de banco **não se aplicam**: o sistema é pequeno e não persiste dados.

## 4. Viabilidade, prazo e riscos

- Escopo viável em poucos dias: nenhuma dependência externa e commits pequenos e revisáveis.
- Principal risco: alterar o texto impresso. Mitigação: golden master + equivalência com o legado em 200 sementes.
- Risco de conflito em `game.py`. Mitigação: um PR por vez e ordem fixa de branches.
- Risco de prazo: etapas de código dependem uma da outra. Mitigação: testes e documentos em paralelo.
- Valor para o negócio: o legado vira base segura para novas regras (por exemplo, novas categorias).
