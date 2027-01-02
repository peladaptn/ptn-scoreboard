"""Atualiza o desenho do escudo dentro de telao/vinheta.js, a partir de telao/escudo.svg.

Uso: python3 icones/vinheta.py   (só é preciso se o escudo mudar)
"""
import json, pathlib, re
import xml.etree.ElementTree as E

telao = pathlib.Path(__file__).resolve().parent.parent / "telao"
svg = (telao / "escudo.svg").read_text()
cor = dict(re.findall(r"\.(cls-\d+)\s*{\s*fill:\s*([^;]+);", svg))
N = "{http://www.w3.org/2000/svg}"
def peca(e): return [cor.get(e.get("class"), "#000"), re.sub(r"\s+", " ", e.get("d"))]
raiz = E.fromstring(svg).find(f"{N}g").find(f"{N}g")
soltas = [peca(e) for e in raiz if e.tag == N + "path"]
grupos = [[peca(e) for e in g if e.tag == N + "path"] for g in raiz if g.tag == N + "g"]
letras, torres = grupos[0], grupos[1:6]
assert len(soltas) == 7 and len(letras) == 12 and len(torres) == 5, "o escudo mudou de estrutura: revisar a vinheta"
# As torres ficam da esquerda para a direita
x0 = lambda t: float(re.match(r"M([\d.]+)", t[0][1]).group(1))
d = dict(corpo=soltas[:4], listras=soltas[4:], letras=letras, torres=sorted(torres, key=x0))
for js in (telao / "vinheta.js", telao.parent / "icones/vinheta-quadro.js"):
    novo, n = re.subn(r"(?m)^const ESCUDO=.*$", lambda m: "const ESCUDO=" + json.dumps(d, separators=(",", ":")) + ";", js.read_text())
    assert n == 1
    js.write_text(novo)
    print(js.name, "atualizado:", len(novo), "bytes")
