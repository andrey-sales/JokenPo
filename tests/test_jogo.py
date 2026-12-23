import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app import app
from gerar_site import gerar
from jogo import (JOGADAS, MAX_HISTORICO, Placar, definir_vencedor, exportar,
                  importar, novos_placares, responder)


class RegrasTest(unittest.TestCase):
    def test_todas_as_combinacoes(self):
        q, g, d = "quartzo", "pergaminho", "podadeira"
        esperado = {
            (q, q): 0, (q, g): 2, (q, d): 1,
            (g, q): 1, (g, g): 0, (g, d): 2,
            (d, q): 2, (d, g): 1, (d, d): 0,
        }
        for (j1, j2), vencedor in esperado.items():
            with self.subTest(j1=j1, j2=j2):
                self.assertEqual(definir_vencedor(j1, j2), vencedor)

    def test_pontuacao(self):
        placar = Placar()
        placar.registrar("quartzo", "podadeira")
        placar.registrar("quartzo", "quartzo")
        self.assertEqual(placar.pontos, [3, 1])
        self.assertEqual([p["numero"] for p in placar.partidas], [1, 2])

    def test_historico_guarda_so_as_ultimas_partidas(self):
        placar = Placar()
        for _ in range(MAX_HISTORICO + 5):
            placar.registrar("quartzo", "quartzo")
        self.assertEqual(len(placar.partidas), MAX_HISTORICO)
        self.assertEqual(placar.partidas[-1]["numero"], MAX_HISTORICO + 5)
        self.assertEqual(placar.pontos, [MAX_HISTORICO + 5] * 2)


class ApiTest(unittest.TestCase):
    def setUp(self):
        self.cliente = app.test_client()

    def jogar(self, **dados):
        return self.cliente.post("/api/jogar", json=dados)

    def test_pagina_abre(self):
        with self.cliente.get("/") as resposta:
            self.assertEqual(resposta.status_code, 200)

    def test_contra_pc_ignora_jogada2_do_navegador(self):
        with patch("jogo.sortear_jogada", return_value="pergaminho"):
            dados = self.jogar(modo="pc", jogada1="quartzo", jogada2="podadeira").get_json()
        self.assertEqual(dados["partida"]["jogada2"], "pergaminho")
        self.assertEqual(dados["placar"]["pontos"], [0, 2])

    def test_modos_tem_placares_separados(self):
        self.jogar(modo="dupla", jogada1="quartzo", jogada2="podadeira")
        self.jogar(modo="pc", jogada1="quartzo")
        estado = self.cliente.get("/api/estado").get_json()
        self.assertEqual(estado["dupla"]["pontos"], [2, 0])
        self.assertEqual(len(estado["pc"]["partidas"]), 1)

    def test_navegadores_nao_compartilham_placar(self):
        self.jogar(modo="pc", jogada1="quartzo")
        outro = app.test_client().get("/api/estado").get_json()
        self.assertEqual(outro["pc"]["partidas"], [])

    def test_zerar_afeta_so_o_modo_pedido(self):
        self.jogar(modo="pc", jogada1="quartzo")
        self.jogar(modo="dupla", jogada1="quartzo", jogada2="quartzo")
        self.cliente.post("/api/zerar", json={"modo": "pc"})
        estado = self.cliente.get("/api/estado").get_json()
        self.assertEqual(estado["pc"], {"pontos": [0, 0], "partidas": []})
        self.assertEqual(estado["dupla"]["pontos"], [1, 1])

    def test_pedidos_invalidos(self):
        for dados in ({}, [], {"modo": "x", "jogada1": "quartzo"},
                      {"modo": "pc", "jogada1": "tijolo"},
                      {"modo": "dupla", "jogada1": JOGADAS[0]},
                      {"modo": [], "jogada1": {}}):
            with self.subTest(dados=dados):
                self.assertEqual(self.cliente.post("/api/jogar", json=dados).status_code, 400)


class SiteEstaticoTest(unittest.TestCase):
    def test_exportar_e_importar_preserva_placares(self):
        placares = novos_placares()
        responder(placares, "jogar", {"modo": "dupla", "jogada1": "quartzo", "jogada2": "podadeira"})
        self.assertEqual(importar(exportar(placares)), placares)

    def test_importar_dados_estragados_comeca_do_zero(self):
        for texto in ("", "x", "{}", "[]", '{"pc": 1, "dupla": 2}'):
            with self.subTest(texto=texto):
                self.assertEqual(importar(texto), novos_placares())

    def test_site_usa_caminhos_relativos(self):
        with tempfile.TemporaryDirectory() as pasta:
            destino = Path(pasta) / "site"
            gerar(destino)
            html = (destino / "index.html").read_text(encoding="utf-8")
            self.assertTrue((destino / "jogo.py").exists())
            self.assertTrue((destino / "social-preview.png").exists())
        self.assertIn('src="static/navegador.js"', html)
        self.assertNotIn('"/static/', html)


if __name__ == "__main__":
    unittest.main()
