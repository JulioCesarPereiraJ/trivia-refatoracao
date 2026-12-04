# Trivia: Refatoração de Sistema Legado

Projeto da disciplina de Evolução de Software (UCSAL, 2026.2).

Código original: https://github.com/jbrains/trivia
(pasta `python3`, commit `ba89bdb`). 

## Estrutura de pastas

- `legacy/`: código original, intocado
- `reference/`: arquivos de referência para o teste golden master

## Fluxo de branches

- `main`: estável, só recebe merge de `develop` nos marcos
- `legacy/original`: cópia intacta do legado, não se mexe (tag `v0-legado`)
- `develop`: integração
  - `chore/baseline`: cópia do legado em `src/trivia/` e base de testes
  - `docs/etapas-1-2`: Etapas 1 e 2
  - `feature/testes-jogo`: golden master, cadastro, categorias e movimento
  - `feature/testes-regras`: respostas, penalidade e vitória
  - `refactor/classes`: modelo `Player`
  - `refactor/regras`: métodos extraídos, constantes e filas de perguntas
  - `refactor/turnos`: guard clauses em `roll()` e `was_correctly_answered()`
  - `refactor/estrutura`: `main.py` e comparação com o legado
  - `chore/modernizacao`: type hints, docstrings e instruções de execução
  - `docs/relatorio-final`: antes/depois, plano de evolução e relatório

Todo trabalho entra em `develop` por Pull Request, com revisão de outro integrante.

## Equipe

- AQUILES SANTOS DE ARAUJO
- JOAO PEDRO GONZAGA CARDOSO
- JULIO CESAR PEREIRA JUNIOR
- NILO CALVIN VIEIRA DOS SANTOS

## Como executar

Requisito: Python 3.12 ou superior.

Localmente, a partir da raiz do repositório:

```powershell
# Windows (PowerShell)
$env:PYTHONPATH = "src"; python -m trivia.main
```

```bash
# Linux / macOS
PYTHONPATH=src python -m trivia.main
```

## Testes

```bash
python -m unittest discover -s tests -t . -v
```
