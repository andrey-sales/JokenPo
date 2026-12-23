# Quartzo, Pergaminho e Podadeira

![Quartzo, Pergaminho e Podadeira](.github/social-preview.png)

Um joken pô para jogar no navegador, contra o PC ou em dupla no mesmo aparelho. Feito com Python e Flask.

## Como rodar

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python app.py
```

Abra http://localhost:5050.

## Regras

- Quartzo quebra a podadeira, a podadeira corta o pergaminho e o pergaminho embrulha o quartzo.
- Vitória vale 2 pontos; empate vale 1 para cada lado.
- No GitHub Pages, o placar fica salvo no navegador. Com o Flask, ele zera ao reiniciar o servidor.
- O histórico guarda as últimas 100 partidas.

## Arquivos

- `jogo.py`: regras e pontuação
- `app.py`: servidor e API
- `gerar_site.py`: gera a versão do GitHub Pages
- `templates/` e `static/`: interface
- `JokePo.Py`: versão original, de terminal

## Publicação

Cada push na `master` testa o projeto e publica o jogo no GitHub Pages. Lá não há servidor: o navegador executa o `jogo.py` com o [Pyodide](https://pyodide.org).

Para gerar o site em `_site/`:

```bash
.venv/bin/python gerar_site.py
```

## Testes

```bash
.venv/bin/python -m unittest
```
