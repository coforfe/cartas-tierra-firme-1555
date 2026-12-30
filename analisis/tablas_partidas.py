#!/usr/bin/env python3
"""Escribe las tablas de la carta 5 en las dos lecturas, entre las marcas <!-- partidas -->, a partir de transcripcion/carta5_partidas_v1.tsv.
Uso: python3 -I analisis/tablas_partidas.py ."""
import csv, os, re, sys
R = sys.argv[1] if len(sys.argv) > 1 else "."
fil = [l for l in open(os.path.join(R, "transcripcion/carta5_partidas_v1.tsv"), encoding="utf8") if not l.startswith("#")]
P = list(csv.DictReader(fil, delimiter="\t")); assert len(P) == 102
EN = [  # de lo largo a lo corto; se aplican en orden
    ("en nombre de don Francisco de la Cueva y a su riesgo", "on behalf of Don Francisco de la Cueva and at his risk"),
    ("pasajero que venía en la nao de Diego Bernal y en el golfo se pasó a esta", "a passenger who was coming in Diego Bernal's ship and changed to this one in mid-ocean"),
    ("Tiene el maestre once barras de plata «que valdrán» esa suma", "The master holds eleven bars of silver, “which will be worth” this sum"),
    ("El mismo y, en su ausencia,", "The same or, in his absence,"), ("Para sí mismo, «de encomienda» (?)", "For himself, “de encomienda” (?)"),
    ("Para sí mismo, o Francisco", "For himself, or Francisco"), ("pasajero, para sí mismo", "passenger, for himself"), ("Para sí mismo", "For himself"),
    ("para cumplir el ánima de un difunto y obras pías", "to fulfil a dead man's bequests for his soul and for pious works"), ("para obras pías", "for pious works"),
    ("Los oficiales, para hacer su voluntad", "The officials, to carry out his wishes"), ("El obispo don", "Bishop Don"),
    ("procurador de la audiencia real de Granada", "attorney at the Royal Audiencia of Granada"), ("procurador", "attorney"),
    ("vecinos de Xerez", "of Xerez"), ("vecino del Almendral", "of El Almendral"), ("Los dichos herederos", "The said heirs"),
    ("Bienes de ciertos difuntos del Perú", "Estates of certain deceased persons in Peru"), ("por bienes de ciertos difuntos", "from the estates of certain deceased persons"),
    ("Bienes de ciertos difuntos", "Estates of certain deceased persons"), ("Bienes de Catalina de Tovar y otros difuntos", "Estates of Catalina de Tovar and others, deceased"),
    ("por bienes de", "from the estate of"), ("Bienes del licenciado", "Estate of the licentiate"), ("Bienes de", "Estate of"), ("Herederos de", "Heirs of"), ("herederos de", "heirs of"),
    ("en nombre de doña", "on behalf of Doña"), ("en nombre de don", "on behalf of Don"), ("en nombre de", "on behalf of"),
    ("María Váez, su mujer, e", "María Váez, his wife, and"), ("[suegra] de", "[mother-in-law] of"), ("suegra de", "mother-in-law of"), ("[apellido dudoso: ¿Mucue…?]", "[doubtful surname: Mucue…?]"),
    ("El licenciado", "The licentiate"), ("el licenciado", "the licentiate"), ("El bachiller", "Bachiller"), ("El doctor", "Doctor"), ("El racionero", "The prebendary"), ("Tesorero don", "The treasurer Don"),
    ("El mismo", "The same"), ("clérigo", "cleric"), ("marinero", "sailor"), ("difunta", "deceased"), ("difunto", "deceased"), ("pasajero", "passenger")]
def en(t):
    for a, b in EN: t = t.replace(a, b)
    return re.sub(r" (y|e|o) (?=[A-ZÍÁ]|the |otros)", lambda m: {"y": " and ", "e": " and ", "o": " or "}[m[1]], t).replace(" and otros", " and others")
NAO = lambda n: (n.split(", que")[0], "Portugal" in n)
def num(n, l): return f"{n:,}".replace(",", "." if l == "es" else ",")
def tablas(l):
    out = []; naos = list(dict.fromkeys(p["nao"] for p in P))
    for n in naos:
        q = [p for p in P if p["nao"] == n]; nom, por = NAO(n); s = {u: sum(int(p["cantidad"]) for p in q if p["unidad"] == u) for u in "pm"}
        tot = {"es": " y ", "en": " and "}[l].join(x for x in (f"{num(s['p'], l)} pesos" if s["p"] else "", f"{num(s['m'], l)} {'marcos' if l == 'es' else 'marks'}" if s["m"] else "") if x)
        if l == "es": out += [f"### En la nao de {nom}" + (", que aportó a Portugal" if por else ""), "", f"*{len(q)} partidas; suman {tot}.*", "", "| Lugar | De | Para | Cantidad |", "|:---:|:---|:---|:---:|"]
        else: out += [f"### In the ship of {nom}" + (", which put in to Portugal" if por else ""), "", f"*{len(q)} entries; they add up to {tot}.*", "", "| Place | From | To | Amount |", "|:---:|:---|:---|:---:|"]
        for p in q:
            a, b, c = p["de"], p["para"], p["nota"]; u = {"es": {"p": "pesos", "m": "marcos de plata"}, "en": {"p": "pesos", "m": "marks of silver"}}[l][p["unidad"]]
            if l == "en": a, b = en(a), en(b); b = b.replace("Don Estevan", "Don Estevan"); c = {"en oro de quilates": "in assayed gold", "en oro": "in gold", "": ""}[c]
            out.append(f"| {p['linea']} | {a} | {b} | {num(int(p['cantidad']), l)} {u}{', ' + c if c else ''} |")
        out.append("")
    return "\n".join(out)
for l, f in (("es", "lectura_tierra_firme.md"), ("en", "lectura_tierra_firme.en.md")):
    f = os.path.join(R, f)
    if not os.path.exists(f): continue
    s = open(f, encoding="utf8").read(); a, b = "<!-- partidas -->\n", "<!-- /partidas -->"
    i, j = s.index(a) + len(a), s.index(b); open(f, "w", encoding="utf8").write(s[:i] + "\n" + tablas(l) + "\n" + s[j:]); print(f, "ok")
