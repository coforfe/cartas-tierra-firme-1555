#!/usr/bin/env python3
"""Escribe las tablas de la clave en los dos README, entre las marcas <!-- tabla --> y <!-- /tabla -->, a partir de analisis/tabla_v2.py.
Uso: python3 -I analisis/clave_en_readme.py ."""
import importlib.util, os, sys
R = sys.argv[1] if len(sys.argv) > 1 else "."; AQUI = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("t", os.path.join(AQUI, "tabla_v2.py")); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
F = {  # forma corta de cada signo: (español, inglés)
 "g": ("g", "g"), "G": ("n con s larga", "n joined to long s"), "s": ("s baja", "low s"), ".": ("punto suelto", "single dot"), "A": ("a con ʒ", "a joined to ʒ"),
 "6": ("σ", "σ"), "b": ("b", "b"), "o": ("o", "o"), "U": ("ε con g", "ε joined to g"), "a": ("a", "a"), "B": ("u con s larga", "u joined to long s"), "r": ("r", "r"),
 "x": ("x", "x"), "K": ("k invertida", "reversed k"), "C": ("a con g abierta", "a joined to open g"), "c": ("c", "c"), "4": ("4", "4"), "S": ("s alta y tendida", "tall slanting s"),
 "n": ("n", "n"), "H": ("g de lazo cerrado", "g with closed loop"), "e": ("e", "e"), "L": ("Λ", "Λ"), "j": ("c vuelta", "reversed c"), "V": ("v doble o cerrada", "double or closed v"),
 "m": ("m", "m"), "N": ("o con r, abiertas", "o joined to r, open"), "M": ("o con r y lazo final", "o joined to r, final loop"), "E": ("d con e", "d joined to e"), "i": ("i", "i"),
 "D": ("d redonda", "round d"), "u": ("u", "u"), "R": ("Λ con g", "Λ joined to g"), "W": ("ω ancha", "wide ω"), "q": ("q", "q"), "y": ("y larga", "long y"),
 "X": ("x con u y un arco encima", "x with u and an arc above"), "w": ("ω", "ω"), "t": ("ρ con rabo", "ρ with a tail"), "3": ("3", "3"), "Q": ("o con rabo", "o with a tail"), "7": ("7", "7"),
 "z": ("θ", "θ"), "P": ("Λ cruzada", "crossed Λ"), "F": ("p cruzada", "crossed p"), "T": ("x cruzada en la base", "x crossed at the foot"), "DR": ("r con u", "r joined to u"),
 "Y": ("trazo alto con v", "tall stroke joined to v"), "J": ("ε con rabo", "ε with a tail"), "CR": ("a con u", "a joined to u"), "CL": ("a con Λ", "a joined to Λ"),
 "GR": ("c con rabo (1)", "c with a tail (1)"), "GL": ("Λ sola (1)", "Λ alone (1)")}
assert set(F) == set(M.TABLA)
ORD = "a b c ç ch cl cr d dr e f fr g gl gr h i j l ll m n ñ o p pl pr qu r rr s t tr u v x y z".split()
assert set(ORD) == {v[0] for v in M.TABLA.values()}
def tabla(k):
    cab = (["Vale", "Ya en la clave de WAINUT", "Hallado aquí"], ["Value", "Already in WAINUT's key", "Found here"])[k]
    fil = []
    for v in ORD:
        a = " · ".join(F[s][k] for s, x in M.TABLA.items() if x[0] == v and x[1] == "W"); b = " · ".join(F[s][k] for s, x in M.TABLA.items() if x[0] == v and x[1] != "W")
        fil.append(f"| **{v}** | {a} | {b} |")
    m = (len(fil) + 1) // 2; out = ["| " + " | ".join(cab) + " |", "|:---:|:---:|:---:|"] + fil
    return "\n".join(out)
for k, f in enumerate(("README.es.md", "README.md")):
    f = os.path.join(R, f); s = open(f, encoding="utf8").read(); a, b = "<!-- tabla -->\n", "<!-- /tabla -->"
    i, j = s.index(a) + len(a), s.index(b); open(f, "w", encoding="utf8").write(s[:i] + "\n" + tabla(k) + "\n\n" + s[j:]); print(f, "ok")
