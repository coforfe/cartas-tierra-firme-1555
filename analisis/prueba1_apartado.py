#!/usr/bin/env python3
"""Prueba 1: ¿la tabla cerrada (v1) da castellano en lo apartado?
Uso: python3 -I analisis/prueba1_apartado.py COPIA... --sale resultados/x.json
Las copias llevan los signos de la lista; los espacios anchos van como « / ». «#» = signo que el lector no pudo copiar.
"""
import importlib.util, json, math, os, random, re, sys, unicodedata
from collections import Counter, defaultdict
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
SEED = 20285001; N = 1000
def carga(n):
    sp = importlib.util.spec_from_file_location(n, os.path.join(AQUI, n + ".py")); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
L = carga("leer"); M = carga("tabla_v1")
def norma(s):
    s = unicodedata.normalize("NFD", s.lower().replace("ñ", "N")); s = "".join(c for c in s if not unicodedata.combining(c)).replace("N", "n")
    s = s.replace("ç", "c").replace("v", "u").replace("b", "u").replace("y", "i").replace("j", "i").replace("x", "i")
    return s
Q = open(os.path.join(RAIZ, "datos/referencia/pg2000_es_quijote.txt"), encoding="utf8").read()
PAL = [w for w in re.findall(r"[a-z]+", norma(Q))]
VOC = Counter(PAL); TOT = sum(VOC.values())
VOCB = {w for w, k in VOC.items() if k >= 3}
def modelo():
    t = "".join(PAL); c4 = Counter(t[i:i+4] for i in range(len(t)-3)); c3 = Counter(t[i:i+3] for i in range(len(t)-3)); return c4, c3
C4, C3 = modelo(); A = 23
def nota(t):
    if len(t) < 4: return -9.0
    return sum(math.log((C4[t[i:i+4]] + 0.1) / (C3[t[i:i+3]] + 0.1 * A)) for i in range(len(t)-3)) / (len(t)-3)
def descifra(lin, T, marcas):
    r = []
    for n, ps in lin:
        r.append(norma("".join(q for q in ("".join(sig(t, T, marcas) for t in p.split()) for p in ps))))
    return [re.sub("[^a-z]", "", x) for x in r]
def sig(t, T, marcas):
    if t.strip("[]?") in ("", "#"): return ""
    b, k = L.partir(t)
    if b in ("VM",): return ""
    if b == "PARA": return "para"
    if b == "DUC": return "ducado"
    if b + k in M.EXCEPCIONES: return T["c"] + marcas["'"]
    if k == ":" or b not in T: return ""
    return T[b] + marcas[k]
FREC = {w for w, k in VOC.items() if k >= 20 and (len(w) >= 2 or w in "aioe")}
MEMO = {}
def parte(w, n=3):
    """¿Se corta w en un maximo de n palabras frecuentes?"""
    if not w: return True
    if n == 0: return False
    if (w, n) not in MEMO: MEMO[w, n] = any(w[:k] in FREC and parte(w[k:], n-1) for k in range(1, len(w)+1))
    return MEMO[w, n]
def trozos(lin, T, marcas):
    """Trozos entre espacios de la copia, sin el primero ni el ultimo de cada linea (pueden estar cortados)."""
    r = [norma("".join(sig(t, T, marcas) for t in w.split())) for _, ps in lin for w in ps[1:-1]]
    return [w for w in r if len(w) >= 3]
def cober(lin, T, marcas):
    ws = trozos(lin, T, marcas); return sum(w in VOCB or parte(w) for w in ws) / max(1, len(ws))
def main():
    a = sys.argv[1:]; sale = a[a.index("--sale")+1] if "--sale" in a else None; fs = [x for x in a if x.endswith(".txt")]
    lin = [(n, ps) for f in fs for n, ps in L.lineas(f)]
    T = {k: v[0] for k, v in M.TABLA.items()}; mk = {"'": "a", ",": "e", "": ""}
    tok = [t for _, ps in lin for p in ps for t in p.split() if t.strip("[]?")]
    noc = sum(t.strip("[]?") == "#" for t in tok); cop = len(tok) - noc
    con = sum(1 for t in tok if t.strip("[]?") != "#" and (L.partir(t)[0] in T or L.partir(t)[0] in M.PALABRAS))
    real = descifra(lin, T, mk); nr = nota("".join(real)); cr = cober(lin, T, mk)
    rnd = random.Random(SEED)
    voc = sorted(k for k, v in T.items() if v in "aeiou" or v == "y"); cns = sorted(k for k in T if k not in voc)
    out = {}
    for nom in ("consonantes", "vocales"):
        ns = []; cs = []
        for i in range(N):
            U = dict(T); m2 = dict(mk)
            if nom == "consonantes":
                vs = [T[k] for k in cns]; rnd.shuffle(vs); U.update(zip(cns, vs))
            else:
                vs = [T[k] for k in voc] + ["a", "e"]; rnd.shuffle(vs); U.update(zip(voc, vs)); m2["'"], m2[","] = vs[-2:]
            d = descifra(lin, U, m2); ns.append(nota("".join(d)))
            if i < 300: cs.append(cober(lin, U, m2))
        out[nom] = {"nota_max": max(ns), "nota_media": sum(ns)/N, "superan": sum(x >= nr for x in ns), "cobertura_media": sum(cs)/len(cs), "cobertura_max": max(cs)}
    ws = trozos(lin, T, mk)
    r = {"ficheros": [os.path.basename(f) for f in fs], "signos": len(tok), "sin_copiar": noc, "con_valor": con/max(1, cop), "nota": nr, "cobertura": cr,
         "palabras_exactas": sum(w in VOCB for w in ws)/max(1, len(ws)), "trozos": len(ws), "barajadas": out,
         "C1": con/max(1, cop) >= 0.90, "C2": all(o["superan"] == 0 for o in out.values()), "C3": cr >= 0.50 and all(o["cobertura_media"] < cr/2 for o in out.values())}
    print(json.dumps(r, ensure_ascii=False, indent=1))
    if sale:
        if os.path.exists(sale): sys.exit("ya existe " + sale)
        json.dump(r, open(sale, "w", encoding="utf8"), ensure_ascii=False, indent=1)
if __name__ == "__main__": main()
