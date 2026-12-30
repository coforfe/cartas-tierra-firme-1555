#!/usr/bin/env python3
"""Aplica una tabla a una copia. Uso: python3 -I analisis/leer.py transcripcion/carta2_v1.txt"""
import importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
def tabla(nombre="tabla_v1"):
    sp = importlib.util.spec_from_file_location(nombre, os.path.join(AQUI, nombre + ".py"))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
def partir(t):
    """signo -> (base, marca)"""
    t = t.replace("?", "").strip("[]")
    m = re.match(r"^(.+?)([',:]?)$", t)
    return (m.group(1), m.group(2)) if m else (t, "")
def signo(t, T, W, marcas={"'": "a", ",": "e", "": ""}, exc={"c:": "da"}):
    b, k = partir(t)
    if b + k in exc: return exc[b + k]
    if not b: return ""
    if k == ":": return ""
    if b in W: return W[b][0]
    if b not in T: return "·"
    return T[b][0] + marcas[k]
def palabra(p, T, W):
    toks = [t for t in p.split() if t.strip("[]?")]
    limpio = [re.sub(r"[\[\]?]", "", t) for t in toks]
    if limpio == ["c", "a"]: return "dicho"
    if limpio == ["c", "a", "q"]: return "dichos"
    return "".join(signo(t, T, W) for t in toks)
def lineas(f):
    for l in open(f, encoding="utf8"):
        if l.startswith("#") or not l.strip(): continue
        n, r = l.rstrip("\n").split(" ", 1)
        yield n, [p.strip() for p in r.split(" / ")]
if __name__ == "__main__":
    M = tabla(sys.argv[2] if len(sys.argv) > 2 else "tabla_v1")
    for n, ps in lineas(sys.argv[1]):
        print(n, " ".join(palabra(p, M.TABLA, M.PALABRAS) for p in ps))
