"""Monta o ambiente de teste (telão + simulador na mesma página, sem Firebase).

Uso: python3 teste/montar.py PASTA_DO_SIMULADOR PASTA_DE_SAIDA ["mudança em teste" ...]
Sem mudanças listadas, a página diz que está igual ao que está no ar.
"""
import json, pathlib, shutil, sys

aqui = pathlib.Path(__file__).resolve().parent
telao, sim, sai = aqui.parent / "telao", pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])


def troca(texto, pares):
    for a, b in pares:
        assert texto.count(a) == 1, f"trecho mudou no original, ajuste o montar.py: {a}"
        texto = texto.replace(a, b)
    return texto


for d in ("telao", "sim"):
    (sai / d).mkdir(parents=True, exist_ok=True)
shutil.copy(aqui / "index.html", sai)
for a in ("escudo.svg", "vinheta.js"):
    shutil.copy(telao / a, sai / "telao")
(sai / "versao.js").write_text("window.PTN_MUDOU=" + json.dumps(sys.argv[3:], ensure_ascii=False) + ";\n")
for d in ("telao", "sim"):
    shutil.copy(aqui / "firebase-local.js", sai / d)
local = ('<script src="config.js"></script>', '<script src="firebase-local.js"></script>')
(sai / "telao/index.html").write_text(troca((telao / "index.html").read_text(), [
    local, ("[import(U+'firebase-app.js'),import(U+'firebase-database.js')]", "[PTN_LOCAL,PTN_LOCAL]")]))
(sai / "sim/index.html").write_text(troca((sim / "index.html").read_text(), [
    local, ("import(`${U}firebase-${m}.js`)", "PTN_LOCAL"),
    ("</style>", "header{display:none!important}#painel{padding-top:16px}\n</style>")]))
print("pronto:", *sorted(str(p.relative_to(sai)) for p in sai.rglob("*") if p.is_file()))
