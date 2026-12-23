# Quartzo, Pergaminho e Podadeira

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
- O placar fica na memória do servidor: ao reiniciar, ele zera.

## Arquivos

- `jogo.py`: regras e pontuação
- `app.py`: servidor e API
- `templates/` e `static/`: interface
- `JokePo.Py`: versão original, de terminal

## Testes

```bash
.venv/bin/python -m unittest
```
