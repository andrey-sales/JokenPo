import json
import random
from dataclasses import asdict, dataclass, field

VENCE = {
    "quartzo": "podadeira",
    "pergaminho": "quartzo",
    "podadeira": "pergaminho",
}
JOGADAS = tuple(VENCE)
MODOS = ("pc", "dupla")

PONTOS_VITORIA = 2
PONTOS_EMPATE = 1
MAX_HISTORICO = 100


def sortear_jogada():
    return random.choice(JOGADAS)


def definir_vencedor(jogada1, jogada2):
    if jogada1 == jogada2:
        return 0
    return 1 if VENCE[jogada1] == jogada2 else 2


@dataclass
class Placar:
    pontos: list = field(default_factory=lambda: [0, 0])
    partidas: list = field(default_factory=list)
    total: int = 0

    def registrar(self, jogada1, jogada2):
        vencedor = definir_vencedor(jogada1, jogada2)
        if vencedor == 0:
            self.pontos[0] += PONTOS_EMPATE
            self.pontos[1] += PONTOS_EMPATE
        else:
            self.pontos[vencedor - 1] += PONTOS_VITORIA

        self.total += 1
        partida = {
            "numero": self.total,
            "jogada1": jogada1,
            "jogada2": jogada2,
            "vencedor": vencedor,
        }
        self.partidas.append(partida)
        del self.partidas[:-MAX_HISTORICO]
        return partida

    def como_dict(self):
        return {"pontos": self.pontos, "partidas": self.partidas}


def novos_placares():
    return {modo: Placar() for modo in MODOS}


def exportar(placares):
    return json.dumps({modo: asdict(placar) for modo, placar in placares.items()})


def importar(texto):
    try:
        dados = json.loads(texto)
        return {modo: Placar(**dados[modo]) for modo in MODOS}
    except (ValueError, KeyError, TypeError):
        return novos_placares()


def responder(placares, acao, dados):
    if acao == "estado":
        return {modo: placar.como_dict() for modo, placar in placares.items()}

    modo = dados.get("modo")
    if modo not in MODOS:
        raise ValueError("Modo de jogo inválido.")

    if acao == "zerar":
        placares[modo] = Placar()
        return {"placar": placares[modo].como_dict()}

    jogada1 = dados.get("jogada1")
    jogada2 = sortear_jogada() if modo == "pc" else dados.get("jogada2")
    if jogada1 not in JOGADAS or jogada2 not in JOGADAS:
        raise ValueError("Jogada inválida.")
    partida = placares[modo].registrar(jogada1, jogada2)
    return {"partida": partida, "placar": placares[modo].como_dict()}
