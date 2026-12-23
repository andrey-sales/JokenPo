const NOMES = { quartzo: "Quartzo", pergaminho: "Pergaminho", podadeira: "Podadeira" };
const JOGADAS = Object.keys(NOMES);
const JOGADORES = { pc: ["Você", "PC"], dupla: ["Jogador 1", "Jogador 2"] };
const DURACAO_SORTEIO = 700;

const $ = (id) => document.getElementById(id);
const botoesJogada = document.querySelectorAll("[data-jogada]");
const botoesModo = document.querySelectorAll("[data-modo]");

let modo = "pc";
let placares = null;
let jogadaGuardada = null; // jogada do Jogador 1 enquanto o Jogador 2 escolhe
let ocupado = false;

async function pedir(url, dados) {
  const opcoes = dados && {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(dados),
  };
  const resposta = await fetch(url, opcoes);
  if (!resposta.ok) throw new Error(`Erro ${resposta.status}`);
  return resposta.json();
}

function textoVencedor(vencedor) {
  if (vencedor === 0) return "Empate";
  if (modo === "pc") return vencedor === 1 ? "Você venceu" : "O PC venceu";
  return `${JOGADORES.dupla[vencedor - 1]} venceu`;
}

function mostrarCarta(lado, jogada, texto = "?") {
  const carta = $(`carta${lado}`);
  carta.className = jogada ? `carta ${jogada}` : "carta";
  if (jogada) {
    carta.innerHTML = `<svg aria-hidden="true"><use href="#i-${jogada}"/></svg>`;
  } else {
    carta.textContent = texto;
  }
  $(`legenda${lado}`).textContent = jogada ? NOMES[jogada] : "";
}

function limparMesa() {
  for (const lado of [1, 2]) {
    mostrarCarta(lado, null);
    $(`lado${lado}`).classList.remove("venceu", "perdeu");
  }
}

function bloquear(valor) {
  ocupado = valor;
  for (const botao of [...botoesJogada, ...botoesModo, $("zerar")]) botao.disabled = valor;
}

function desenharPlacar() {
  const { pontos, partidas } = placares[modo];
  $("pontos1").textContent = pontos[0];
  $("pontos2").textContent = pontos[1];
  $("vazio").hidden = partidas.length > 0;
  $("zerar").hidden = partidas.length === 0;
  $("partidas").replaceChildren(...[...partidas].reverse().map((p) => {
    const item = document.createElement("li");
    const numero = document.createElement("span");
    numero.className = "numero";
    numero.textContent = p.numero;
    const jogadas = document.createElement("span");
    jogadas.textContent = `${NOMES[p.jogada1]} × ${NOMES[p.jogada2]}`;
    const resultado = document.createElement("strong");
    resultado.textContent = textoVencedor(p.vencedor);
    item.append(numero, jogadas, resultado);
    return item;
  }));
}

function novaRodada() {
  jogadaGuardada = null;
  limparMesa();
  $("aviso").textContent = modo === "pc" ? "Escolha sua jogada" : "Jogador 1, escolha sem o outro ver";
}

function trocarModo(novo) {
  modo = novo;
  botoesModo.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.modo === modo)));
  $("nome1").textContent = JOGADORES[modo][0];
  $("nome2").textContent = JOGADORES[modo][1];
  novaRodada();
  desenharPlacar();
}

async function escolher(jogada) {
  if (ocupado) return;
  if (modo === "dupla" && !jogadaGuardada) {
    limparMesa();
    jogadaGuardada = jogada;
    mostrarCarta(1, null, "✓");
    $("aviso").textContent = "Jogador 2, sua vez";
    document.activeElement?.blur(); // o foco no botão entregaria a jogada
    return;
  }

  const dados = modo === "pc"
    ? { modo, jogada1: jogada }
    : { modo, jogada1: jogadaGuardada, jogada2: jogada };
  bloquear(true);
  limparMesa();
  $("aviso").textContent = "Jo, ken, pô!";
  $("mesa").classList.add("sorteando");
  try {
    const [{ partida, placar }] = await Promise.all([
      pedir("/api/jogar", dados),
      new Promise((pronto) => setTimeout(pronto, DURACAO_SORTEIO)),
    ]);
    placares[modo] = placar;
    mostrarCarta(1, partida.jogada1);
    mostrarCarta(2, partida.jogada2);
    if (partida.vencedor) {
      $(`lado${partida.vencedor}`).classList.add("venceu");
      $(`lado${3 - partida.vencedor}`).classList.add("perdeu");
    }
    $("aviso").textContent = textoVencedor(partida.vencedor);
    desenharPlacar();
  } catch {
    $("aviso").textContent = "Não deu para falar com o servidor. Jogue de novo.";
  } finally {
    jogadaGuardada = null;
    $("mesa").classList.remove("sorteando");
    bloquear(false);
  }
}

async function zerar() {
  if (!confirm("Zerar o placar e o histórico deste modo?")) return;
  bloquear(true);
  try {
    placares[modo] = (await pedir("/api/zerar", { modo })).placar;
    novaRodada();
    desenharPlacar();
  } catch {
    $("aviso").textContent = "Não deu para zerar o placar. Tente de novo.";
  } finally {
    bloquear(false);
  }
}

botoesJogada.forEach((b) => b.addEventListener("click", () => escolher(b.dataset.jogada)));
botoesModo.forEach((b) => b.addEventListener("click", () => trocarModo(b.dataset.modo)));
$("zerar").addEventListener("click", zerar);
document.addEventListener("keydown", (evento) => {
  if (evento.repeat || evento.ctrlKey || evento.metaKey || evento.altKey) return;
  const jogada = JOGADAS[Number(evento.key) - 1];
  if (jogada) escolher(jogada);
});

bloquear(true);
pedir("/api/estado")
  .then((estado) => {
    placares = estado;
    bloquear(false);
    desenharPlacar();
  })
  .catch(() => { $("aviso").textContent = "Não deu para carregar o jogo. Recarregue a página."; });
