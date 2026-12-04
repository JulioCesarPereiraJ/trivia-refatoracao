from dataclasses import dataclass


@dataclass
class Player:
    """Dados de um participante."""

    name: str
    position: int = 0
    coins: int = 0
    in_penalty_box: bool = False