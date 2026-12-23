import shutil
from pathlib import Path

from app import app

RAIZ = Path(__file__).parent
DESTINO = RAIZ / "_site"


def gerar(destino=DESTINO):
    shutil.rmtree(destino, ignore_errors=True)
    shutil.copytree(RAIZ / "static", destino / "static")
    shutil.copy(RAIZ / "jogo.py", destino)
    shutil.copy(RAIZ / ".github" / "social-preview.png", destino)
    app.config["NO_NAVEGADOR"] = True
    try:
        html = app.test_client().get("/").get_data(as_text=True)
    finally:
        app.config["NO_NAVEGADOR"] = False
    (destino / "index.html").write_text(html.replace('"/static/', '"static/'), encoding="utf-8")


if __name__ == "__main__":
    gerar()
    print(f"Site gerado em {DESTINO}")
