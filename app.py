"""Servidor web do jogo."""
import os
import secrets

from flask import Flask, jsonify, render_template, request, session

from jogo import JOGADAS, MODOS, Placar, sortear_jogada

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

# Placares em memória, um conjunto por navegador. Reiniciar o servidor zera tudo.
placares = {}


def placares_do_visitante():
    visitante = session.setdefault("visitante", secrets.token_hex(16))
    if visitante not in placares:
        placares[visitante] = {modo: Placar() for modo in MODOS}
    return placares[visitante]


def ler_pedido():
    dados = request.get_json(silent=True)
    return dados if isinstance(dados, dict) else {}


def erro(mensagem):
    return jsonify(erro=mensagem), 400


@app.get("/")
def pagina():
    return render_template("index.html")


@app.get("/api/estado")
def estado():
    return jsonify({modo: p.como_dict() for modo, p in placares_do_visitante().items()})


@app.post("/api/jogar")
def jogar():
    dados = ler_pedido()
    modo, jogada1 = dados.get("modo"), dados.get("jogada1")
    if modo not in MODOS:
        return erro("Modo de jogo inválido.")

    # Contra o PC, quem sorteia é sempre o servidor.
    jogada2 = sortear_jogada() if modo == "pc" else dados.get("jogada2")
    if jogada1 not in JOGADAS or jogada2 not in JOGADAS:
        return erro("Jogada inválida.")

    placar = placares_do_visitante()[modo]
    partida = placar.registrar(jogada1, jogada2)
    return jsonify(partida=partida, placar=placar.como_dict())


@app.post("/api/zerar")
def zerar():
    modo = ler_pedido().get("modo")
    if modo not in MODOS:
        return erro("Modo de jogo inválido.")
    placar = Placar()
    placares_do_visitante()[modo] = placar
    return jsonify(placar=placar.como_dict())


if __name__ == "__main__":
    app.run(port=int(os.environ.get("PORT", 5050)))
