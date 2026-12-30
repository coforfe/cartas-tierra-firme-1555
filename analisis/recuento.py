#!/usr/bin/env python3
"""Cuenta los signos de las copias de edicion y escribe la lectura renglon a renglon con la tabla v2.
Uso: python3 -I analisis/recuento.py .   -> resultados/recuento_v1.json y resultados/lectura_v2_renglon_a_renglon.txt"""
import importlib.util, json, os, re, sys
from collections import Counter
R = sys.argv[1] if len(sys.argv) > 1 else "."; AQUI = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("leer", os.path.join(AQUI, "leer.py")); L = importlib.util.module_from_spec(sp); sp.loader.exec_module(L)
M = L.tabla("tabla_v2"); V1 = L.tabla("tabla_v1")
F = [("rotulo 1", "rotulo_im04_v1"), ("carta 2", "carta2_v1"), ("rotulo 2", "rotulo_im08_v1"), ("carta 3", "carta3_v1"), ("carta 4", "carta4_im13_15_v1"), ("carta 5", "carta5_im17_19_v1"),
     ("carta 5", "carta5_im21_26_v1"), ("cartas 4 y 5, paginas apartadas", "apartado_edicion_v1")]
c = {}; sal = []
for n, f in F:
    k = c.setdefault(n, Counter()); filas = []
    for l, ps in L.lineas(os.path.join(R, "transcripcion", f + ".txt")):
        filas.append((l, " ".join(L.palabra(p, M.TABLA, M.PALABRAS, True) for p in ps)))
        for p in ps:
            if re.sub(r"[\[\]?]", "", p).strip(): k["grupos entre espacios"] += 1
            for t in p.split():
                s = re.sub(r"[\[\]?]", "", t)
                if not s: continue
                k["signos"] += 1
                if "?" in t: k["con duda de forma"] += 1
                if s == "#": k["sin copiar"] += 1; continue
                b, m = L.partir(s)
                if m == ":" and s != "c:": k["anulados"] += 1; continue
                o = M.PALABRAS[b][1] if b in M.PALABRAS else M.TABLA[b][1] if b in M.TABLA else None
                k[{"W": "valor de WAINUT", "N": "valor hallado aqui (tabla v1)", "2": "valor hallado aqui (tabla v2)", None: "sin valor"}[o]] += 1
    filas.sort(key=lambda x: (int(x[0].split(".")[0].rstrip("m")) if x[0].split(".")[0].isdigit() else int(re.match(r"\d+", x[0]).group()), "m" not in x[0], x[0]))
    sal += ["", f"== {n} ({f}.txt)"] + [f"{a:7s}{b}" for a, b in filas]
T = Counter()
for n in c: T.update(c[n])
c["total"] = T
json.dump(c, open(os.path.join(R, "resultados/recuento_v1.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
open(os.path.join(R, "resultados/lectura_v2_renglon_a_renglon.txt"), "w", encoding="utf8").write("Lo que da la tabla v2 (analisis/tabla_v2.py) sobre las copias, sin retocar. «·» = signo sin valor o sin copiar. Las palabras van cortadas como en el papel.\n" + "\n".join(sal) + "\n")
print(json.dumps(c, ensure_ascii=False, indent=1))
