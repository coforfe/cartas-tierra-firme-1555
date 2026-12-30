#!/usr/bin/env python3
"""Prueba 2: ¿coincide la lectura de la carta 3 con el texto en claro guardado en Simancas (CCA,DIV,40,67 6)?
Hecha el 30-12-2026 DESPUES de leer la carta y de encontrar el claro: ni sellada ni ciega. La tabla v1 y la copia de la carta 3 son las de los
commits 215dcaf y cce4a77, anteriores al hallazgo. Se comparan los renglones 9.01 a 11.11 (el claro acaba ahi).
Parecido = 1 - distancia de edicion / largo mayor, letra a letra, sin espacios y sin distinguir u/v/b, i/y/j/x, c/ç, h, letras dobles.
Uso: python3 -I analisis/prueba2_minuta_simancas.py .   -> resultados/prueba2_minuta_simancas.json y .txt"""
import difflib, importlib.util, json, multiprocessing as mp, os, random, re, sys, unicodedata
import numpy as np
R = sys.argv[1] if len(sys.argv) > 1 else "."; AQUI = os.path.dirname(os.path.abspath(__file__)); SEED = 20285002; N = 1000
def carga(n):
    sp = importlib.util.spec_from_file_location(n, os.path.join(AQUI, n + ".py")); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
L = carga("leer"); M = carga("tabla_v1")
def norma(s):
    s = s.lower().replace("v. m.", "§").replace("v.m.", "§").replace("ñ", "n").replace("ç", "c").replace("th", "t")
    s = "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))
    for a, b in (("v", "u"), ("b", "u"), ("y", "i"), ("j", "i"), ("h", ""), ("qu", "cu")): s = s.replace(a, b)
    s = re.sub(r"[^a-z§]", "", s)
    return re.sub(r"(.)\1", r"\1", s)
def dist(a, b):
    a = np.frombuffer(a.encode("utf-32-le"), dtype=np.uint32); b = np.frombuffer(b.encode("utf-32-le"), dtype=np.uint32)
    ix = np.arange(len(b) + 1); f = ix.copy()
    for i, x in enumerate(a, 1):
        g = np.empty_like(f); g[0] = i; g[1:] = np.minimum(f[1:] + 1, f[:-1] + (b != x)); f = np.minimum.accumulate(g - ix) + ix
    return int(f[-1])
def lee(T, marcas):
    r = []
    for n, ps in L.lineas(os.path.join(R, "transcripcion/carta3_v1.txt")):
        p, l = map(int, n.split("."))
        if (p, l) <= (11, 11): r.append(" ".join(L.palabra(q, T, M.PALABRAS, True) if marcas is None else palabra(q, T, marcas) for q in ps))
    return r
def palabra(q, T, mk):
    toks = [re.sub(r"[\[\]?]", "", t) for t in q.split()]; toks = [t for t in toks if t]
    if toks[:2] == ["c", "a"] and len(toks) <= 3 and toks[2:] in ([], ["q"]): return "dicho" + ("s" if len(toks) == 3 else "")
    s = ""
    for k, t in enumerate(toks):
        b, m = L.partir(t)
        if t == "c:": s += T["c"][0] + mk["'"] if toks[k + 1:k + 2] == ["R"] else ""; continue
        if m == ":": continue
        s += M.PALABRAS[b][0] if b in M.PALABRAS else T[b][0] + mk[m] if b in T else ""
    return s
cl = [l for l in open(os.path.join(R, "transcripcion/simancas_67_6_claro_v1.txt"), encoding="utf8") if not l.startswith("#")]
claro = " ".join(re.sub(r"\S+\{([^}]*)\}", r"\1", l.strip()) for l in cl)
nues = " ".join(lee(M.TABLA, None)); a, b = norma(nues), norma(claro)
par = lambda x: 1 - dist(x, b) / max(len(x), len(b))
salto = "que truxo alli vna nao de la nueba españa y mas otros veynte y cinco mil pesos "
assert salto in claro
b2 = norma(claro.replace(salto, "", 1)); p = par(a); p2 = 1 - dist(a, b2) / max(len(a), len(b2))
rnd = random.Random(SEED); cons = sorted(k for k, v in M.TABLA.items() if v[0] not in "aeiou"); voc = sorted(k for k, v in M.TABLA.items() if v[0] in "aeiou")
def sorteo(que):
    T = dict(M.TABLA); mk = {"'": "a", ",": "e", "": ""}
    if que == "consonantes":
        v = [T[k] for k in cons]; rnd.shuffle(v); T.update(zip(cons, v))
    else:
        v = [T[k] for k in voc]; rnd.shuffle(v); T.update(zip(voc, v)); x = rnd.sample("aeiou", 2); mk["'"], mk[","] = x
    return T, mk
def mide(x): return par(norma(" ".join(lee(*x))))
res = {"letras": {"lectura": len(a), "claro": len(b)}, "parecido": round(p, 4), "parecido sin el salto del secretario (9.04)": round(p2, 4)}
for q in ("consonantes", "vocales"):
    with mp.get_context("fork").Pool(min(8, os.cpu_count() or 2)) as pool: x = pool.map(mide, [sorteo(q) for _ in range(N)], chunksize=25)
    res["barajadas, " + q] = {"max": round(max(x), 4), "media": round(sum(x) / N, 4), "iguales o mejores": sum(y >= p for y in x)}
w1, w2 = [[w for w in re.findall(r"[^\s]+", s.replace("V. M.", "V.M."))] for s in (nues, claro)]
sm = difflib.SequenceMatcher(None, a, b2, autojunk=False); dif = []
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op != "equal": dif.append(f"{a[max(0,i1-12):i1]}[{a[i1:i2]}|{b2[j1:j2]}]{a[i2:i2+10]}")
res["diferencias (lectura | claro)"] = len(dif)
json.dump(res, open(os.path.join(R, "resultados/prueba2_minuta_simancas.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
open(os.path.join(R, "resultados/prueba2_minuta_simancas_diferencias.txt"), "w", encoding="utf8").write("Carta 3 (tabla v1), renglones 9.01-11.11, frente al claro de Simancas. [lo nuestro|lo del claro], ya sin distinguir u/v/b, i/y/j, h ni letras dobles, y quitado el salto del renglon 9.04.\n" + "\n".join(dif) + "\n")
print(json.dumps(res, ensure_ascii=False, indent=1)); print("\n".join(dif))
