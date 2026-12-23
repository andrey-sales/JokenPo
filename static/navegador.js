const PYODIDE = "https://cdn.jsdelivr.net/pyodide/v314.0.8/full/";
const CHAVE = "jokenpo";

const PONTE = `
import json
import jogo

placares = jogo.novos_placares()

def carregar(texto):
    global placares
    placares = jogo.importar(texto)

def pedir(acao, texto):
    resposta = jogo.responder(placares, acao, json.loads(texto))
    return json.dumps([resposta, jogo.exportar(placares)])
`;

function lerSalvo() {
  try { return localStorage.getItem(CHAVE); } catch { return null; }
}

function salvar(texto) {
  try { localStorage.setItem(CHAVE, texto); } catch { return; }
}

async function iniciarPython() {
  const [{ loadPyodide }, codigo] = await Promise.all([
    import(`${PYODIDE}pyodide.mjs`),
    fetch("jogo.py").then((r) => {
      if (!r.ok) throw new Error(`Erro ${r.status}`);
      return r.text();
    }),
  ]);
  const python = await loadPyodide({ indexURL: PYODIDE });
  python.FS.writeFile("jogo.py", codigo);
  python.runPython(PONTE);
  const salvo = lerSalvo();
  if (salvo) python.globals.get("carregar")(salvo);
  return python.globals.get("pedir");
}

const pythonPronto = iniciarPython();

window.pedirNoNavegador = async (acao, dados = {}) => {
  const pedir = await pythonPronto;
  const [resposta, estado] = JSON.parse(pedir(acao, JSON.stringify(dados)));
  if (acao !== "estado") salvar(estado);
  return resposta;
};
