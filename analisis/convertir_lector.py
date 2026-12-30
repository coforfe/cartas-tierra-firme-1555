#!/usr/bin/env python3
"""Pasa las copias ciegas (nombres neutros) a los signos de la tabla, sin cambiar nada mas.
Uso: python3 -I analisis/convertir_lector.py salida.txt copia_A.txt copia_B.txt copia_C.txt"""
import importlib.util, os, sys
A = os.path.dirname(os.path.abspath(__file__)); sp = importlib.util.spec_from_file_location("f", os.path.join(A, "formas_lector.py")); F = importlib.util.module_from_spec(sp); sp.loader.exec_module(F)
sal, *ent = sys.argv[1:]
if os.path.exists(sal): sys.exit("ya existe: " + sal)
IM = {"A": "14", "B": "20", "C": "23"}; r = ["# Copia ciega de las imagenes 14 (A), 20 (B) y 23 (C), pasada a los signos de la tabla por analisis/convertir_lector.py. No se corrige."]; mal = 0
for f in ent:
    for l in open(f, encoding="utf8"):
        l = l.strip()
        if not l or l.startswith("#"): continue
        n, _, t = l.partition(" "); o = []
        for x in t.split():
            y = x if x == "/" else F.vuelta(x); mal += (y.startswith("#") and not x.startswith("#")); o.append(y)
        r.append(f"{IM[n[0]]}.{n[1:]} " + " ".join(o))
open(sal, "w", encoding="utf8").write("\n".join(r) + "\n"); print(len(r) - 1, "lineas; codigos fuera de la lista:", mal)
