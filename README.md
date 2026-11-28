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
  - `docs`: Etapas 1 e 2, relatório e apresentação
  - `feature/testes-jogo`
  - `feature/testes-regras`
  - `refactor/estrutura`
  - `refactor/classes`
  - `refactor/regras`
  - `chore/modernizacao`

Todo trabalho entra em `develop` por Pull Request, com revisão de outro integrante.

## Equipe

- AQUILES SANTOS DE ARAUJO
- JOAO PEDRO GONZAGA CARDOSO
- JULIO CESAR PEREIRA JUNIOR
- NILO CALVIN VIEIRA DOS SANTOS
