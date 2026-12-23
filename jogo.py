"""Regras do Quartzo, Pergaminho e Podadeira. Não depende da web."""
import random
from dataclasses import dataclass, field

# Cada jogada aponta para a jogada que ela vence.
VENCE = {
    "quartzo": "podadeira",
    "pergaminho": "quartzo",
    "podadeira": "pergaminho",
}
JOGADAS = tuple(VENCE)
MODOS = ("pc", "dupla")

PONTOS_VITORIA = 2
PONTOS_EMPATE = 1


def sortear_jogada():
    return random.choice(JOGADAS)


def definir_vencedor(jogada1, jogada2):
    """Retorna 1 ou 2 para o jogador vencedor, ou 0 em caso de empate."""
    if jogada1 == jogada2:
        return 0
    return 1 if VENCE[jogada1] == jogada2 else 2


@dataclass
class Placar:
    """Pontos e histórico de um modo de jogo."""

    pontos: list = field(default_factory=lambda: [0, 0])
    partidas: list = field(default_factory=list)

    def registrar(self, jogada1, jogada2):
        vencedor = definir_vencedor(jogada1, jogada2)
        if vencedor == 0:
            self.pontos[0] += PONTOS_EMPATE
            self.pontos[1] += PONTOS_EMPATE
        else:
            self.pontos[vencedor - 1] += PONTOS_VITORIA

        partida = {
            "numero": len(self.partidas) + 1,
            "jogada1": jogada1,
            "jogada2": jogada2,
            "vencedor": vencedor,
        }
        self.partidas.append(partida)
        return partida

    def como_dict(self):
        return {"pontos": self.pontos, "partidas": self.partidas}
