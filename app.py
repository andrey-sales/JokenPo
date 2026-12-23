import os
import secrets

from flask import Flask, jsonify, render_template, request, session

from jogo import novos_placares, responder

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["NO_NAVEGADOR"] = False

placares = {}


def placares_do_visitante():
    visitante = session.setdefault("visitante", secrets.token_hex(16))
    return placares.setdefault(visitante, novos_placares())


@app.get("/")
def pagina():
    return render_template("index.html", no_navegador=app.config["NO_NAVEGADOR"])


@app.get("/api/estado")
def estado():
    return jsonify(responder(placares_do_visitante(), "estado", {}))


@app.post("/api/<any(jogar, zerar):acao>")
def agir(acao):
    dados = request.get_json(silent=True)
    if not isinstance(dados, dict):
        dados = {}
    try:
        return jsonify(responder(placares_do_visitante(), acao, dados))
    except ValueError as erro:
        return jsonify(erro=str(erro)), 400


if __name__ == "__main__":
    app.run(port=int(os.environ.get("PORT", 5050)))
