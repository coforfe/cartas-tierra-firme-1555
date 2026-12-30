#!/usr/bin/env python3
"""Copia de edicion de las imagenes 14, 20 y 23. Parte de transcripcion/apartado_lector_v1.txt (copias ciegas, que no se
tocan) y aplica las correcciones de abajo, hechas a la vista de las fotos y DESPUES de la prueba 1.
Uso: python3 -I analisis/edicion_apartado.py .   -> transcripcion/apartado_edicion_v1.txt"""
import os, sys
C = [  # (linea, lo que copio el lector, lo que se ve al repasar)
 ("14.m1", "w? b / i' u, q / r . A g j", "[w b] / i' u, q r . A / g j"),
 ("14.m3", "N? / M, m, q w, / R", "[. ] N / M, m, q w, R"),
 ("14.01", "c, a' i' N / D' / N c b / 3 . m . s u, / g D . m 6", "c, / a' K' N / D' N c b / 3 . m . s u, / g D . m 6"),
 ("14.01", "i 6 c, N 6 q", "i 6 c, M 6 q"),
 ("14.02", "y' / a, R", "y' a, R"), ("14.02", "H' / y, / R / i 6 N / s 6? / R / M, V:? / g y o / g y . s N w b?", "H' / y, R / x 6 N S 6 R M, V: / g / y o / g y . s N w b"),
 ("14.03", "y, / u' / M, m, q w, / R / PARA:? T? b 3, / s A?", "y, u' / M, m, q w, R / T b 3, s R"), ("14.03", "r' R 3' e' j / w' N / i 6 x b / y' a, N 6 q", "r' R 3' e' j / w' N i 6 x b / y' a, M 6 q"),
 ("14.04", "i 6 / R D, / s q w' / g R M' c' / w, m, N 6 q / S? N w, N c . c b / D, / m 6 3, / A m'", "i 6 R D, / s q w' / g R M' c' / w, m, M 6 q / s N w, N c . c b / D, / m 6 / 3, R m'"),
 ("14.06", "M' w' / L 6 w' e,?", "M' w' L 6 w' e,"), ("14.06", "g u: / u . A q", "g u: u . A q"),
 ("14.07", "c b / N . m,? . c 6 q / 7 / # N r . q x 6 q / D, / i' X N / g / e N,? c . g q / i 6 R / M' N c' .? c b / c, VM / y,", "c b M . m . x 6 q / 7 / F' N r . q x 6 q / D, / i' X g N / g / e N, c . g q / i 6 R / M' N c' c b / c, / VM / y,"),
 ("14.08", "c b? q", "c 6 q"), ("14.08", "i 6 x b?", "i 6 x 6"),
 ("14.09", "i' X / n, / c, A / 7 / c b? u, q", "i' X g n, / c, / A 7 c 6 u, q"), ("14.09", "i, A? y 6 m' q", "i, R y 6 m' q"), ("14.09", "c, VM / i' X N", "c, / VM / i' X g N"),
 ("14.10", "M' N c' / c' R? y b / x b / W A", "M' N c' / c' R / y b x b W A"),
 ("14.11", "N: i? / M . j / i, y 6 q / D, / y 6 N 3,", "N: i: / M . j / i, y 6 q / D, / y 6 N / 3,"),
 ("14.12", "x 6 q / w' q c, / M' / s q t: t, q", "x 6 q w' q / c, / M' s q t: t, q"), ("14.12", "g r' / W s w 6 q / N 6 N w' u' N / t, q x o", "g r' W s w 6 q / M 6 N w' u' N / t, q / x o"),
 ("14.13", "M' u' 3, / c . q", "M' u' 3, c . q"), ("14.14", "N b / N w'", "M b N w'"), ("14.14", "m 6 3, / r .", "m 6 3, r ."),
 ("14.15", "N? . j / r . N: D: / s N w b", "M . j / r . N: D: s N w b"), ("14.15", "M' u' 3, / c . q", "M' u' 3, c . q"),
 ("14.16", "t, o . s N w' q / 7 / D' w b / R? o,", "t, z . s N w' q / 7 / D' w b R z,"),
 ("14.17", "M' u' 3, / c . q", "M' u' 3, c . q"), ("14.17", "w 6 M' u 6 N / c, / L 6? q", "w 6 M' u 6 N / c, / L 6 q"), ("14.17", "i 6 y . a 6 q", "i 6 y . w 6 q"),
 ("14.18", "T . M, u' / c, q w'", "T . M, u' / c, q w'"), ("14.18", "x? 6 N b", "x 6 M b"), ("14.18", "x 6 N w . / s m, / s N / A t' u,", "x 6 N w . s m, / s N / A t' / u,"),
 ("14.19", "s N a . g u 6 M'? / g i' R w,", "s N a . g u 6 N / g i' R w,"), ("14.19", "n' q w' / u 6 N / c, V A q / g X", "n' q w' u 6 N / c, V A q / g X"),
 ("14.20", "y, / u' N / M, m, q w, / R", "y, u' N / M, m, q w, R"), ("14.20", "x 6? y' q", "x 6 y' q"),
 ("14.22", "M' u' 3, / c . q / i 6 x 6 M' q / R M, m 6 q", "M' u' 3, c . q / i 6 x 6 / M' q / A / M, m 6 q"), ("14.22", "D' L, q / 6:", "D' L, q"),
 ("14.23", "S o s / g / i 6 R c' c b / s m: j / x b N y, / c b", "S o s / g x 6 R c' c b / s m, j / x b N y, e b"), ("14.23", "H' o . s N c'", "H' z . s N c'"), ("14.23", "e? o s o, q", "e o s z, q"),
 ("14.24", "A S . r . g L, q / L 6 q / i? o c . s y, N / w b / M' R", "A S . r . g L, q / L 6 q / i o c . s y, N / w b M' R"), ("14.24", "PARA VM / s N", "PARA / VM / s N"),
 ("14.25", "H' N / g / i 6 R w' c b", "H' N / g i 6 R w' c b"), ("14.25", "g / i 6 R w o n' j", "g / i 6 R w o n' j"),
 ("14.26", "i 6 R w b / T . M, u b?", "i 6 R w b / T . M, u b"), ("14.26", "g y' N / L o r' R", "g / y' N L o r' R"), ("14.26", "PARA 3 . s u,", "H o 3 . s u,"),
 ("14.27", "s N / t: t, / w' u . S'", "s N t: t, / w' u . S'"), ("14.27", "c, j g R M' c' / c, W? . s", "c, j / g R M' c' / c, / w . s"),
 ("14.28", "W g / S . R? M,", "W g / S . R M,"), ("14.28", "g y o r' R / n 6 / x 6 q / M, / u 6 r u . n o s z / s' R N: s' N", "g / y o / r' R n 6 / x 6 q M, / u 6 DR . n o s z / S' R N: S' N"),
 ("14.29", "w o 3 . s,? y, / N / a o s m'", "w o 3 . s y, N / a o s m'"), ("14.29", "u' o b N", "u' z b N"), ("14.29", "w 6 c b / 7 / y . / y b B u' y,", "w 6 c b / 7 / y . / y b B u' y,"),
 ("20.01", "u' N 6 q", "u' M 6 q"), ("20.01", "g L 6 N / y b / c, N 6 N w, / M' / x 6? b / R", "g L 6 N y b / c, / M 6 N w, / M' Y b R"),
 ("20.03", "y, / a' q w . g N", "y, a' q w . g N"), ("20.03", "r . A m, u' 6 / i, r u 6 / 3' m, n' q / PARA / A", "r . A m, u 6 / i, DR 6 / 3' m, n' q / PARA / A"),
 ("20.04", "s N A u 6 / t, o .", "s N / A u 6 / t, z ."), ("20.05", "r . A' m, u 6 / i, r u 6? / a, m, n' q", "r . A m, u 6 / i, DR 6 / a, m, n' q"),
 ("20.05", "x o N? / L? . R s j g m .", "x o M i L . R / s j / g m ."), ("20.06", "M' / c, / U N / c . s o N w b / 7 A B,? u' q'? / i . g q", "M' / c, / U N / c . S o N w b / 7 / A a u' q / i . g q"),
 ("20.06", "7 r . N", "7 / r . N"), ("20.08", "x 6 w' N / c . s o", "x 6 w' N / c . S o"),
 ("20.09", "n 6 / N r / L b L? b / i, z / PARA c . c: s n b? / c . g 3: z / a, o, W 7 j", "n 6 N r' L b / L b i, z / PARA / c . c: s n b / c . g 3: z / a, z, W 7 j"), ("20.10", "t, e? N w'", "t, e N w'"),
 ("20.12", "g L 6 N / y b / c, N 6 N / w, M' r? 6 R / M? . j / 7 D' t b?", "g L 6 N y b / c, / M 6 N w, / M' Y 6 R / M . j / 7 / D' t b"), ("20.13", "y, e q j?", "y, e q"),
 ("20.14", "y, / a' q w . g N", "y, a' q w . g N"), ("20.14", "PARA c . s n 6 / # N? b N w, y . m b", "PARA / c . s n 6 / c: M b N w, y . m b"), ("20.15", "w'?", "w'"),
 ("20.16", "H, / R m' N c b / c o u' N n' / PARA,?", "H, R m' N c b / c, / o u' N n' / PARA"), ("20.17", "H' o, A? / y o 3 b / L o N w' r", "H' z, R / y o / 3 b L o N w' c"),
 ("20.17", "D . m, . s N w 6 q / 7 / 3, o? N w, / 7 A C b", "D . m . s N w 6 q / 7 / 3, e N w, / 7 / A C b"), ("20.18", "x b R / a . s m, q / c, / e? o g N / N? b u 6 N / c . s o N w b / M:? 6 / M: . j: / 7:", "i 6 R / a . s m, q / c, / e o g N / M b u 6 N / c . S o N w b / M: 6: M: . j: 7:"),
 ("20.19", "w? 6 q", "w 6 q"), ("20.20", "a, m . w b / c . g z / a b / L' E A / PARA s j / L . r, N r . g c b / M' N y . V g y, e? q", "a, m . w b / c . g z / a b L' E A / PARA / s j / L . r, N r . g c b / M' N y . V g / y, e q"),
 ("20.21", "7 3, e N w,", "7 / 3, e N w,"), ("20.22", "g N w? b / m . A? / M' / R x 6 q", "g N w b m . A / M' R x 6 q"),
 ("20.23", "F'? N / x . q x b / c, g L, V . g q / PARA / H, / R m' N c b", "F' N r . q x b / c, / g L, V . g q: / PARA / H, R m' N c b"), ("20.23", "T b x o", "T b x o"),
 ("20.24", "u' c b R / c, a' / g U / c i? s N r . g / u, g j / c, / w'? / m' c' / r . / s N w b / 7", "u' c b R / c, / L' / g U c . s N r . g / u, g j / c, / GR' m' c' / r . s N w b / 7"), ("20.25", "c? . s z / M' / R x 6 q", "c . s z / M' R x 6 q"),
 ("23.01", "c, N 6 N / w . V g", "c, / M 6 N w . V g"), ("23.01", "x 6 q w' N r' / c, g n o e L' R / s N A u 6", "x 6 q w' N r' / c, / g n o e L' R / s N / A u 6"), ("23.02", "A? / C b r .", "A C b r ."), ("23.02", "7 D' w 6 A o,", "7 / D' t b"),
 ("23.03", "c b w b / A? / M' j c b m' c b / PARA / c b K? c? g / x 6 q w' N r' F' N x 6 y' r .", "c b x t b R / M' j c b m' c b / PARA / c b E g / x 6 q w' N r' / F' N x 6 / r ."), ("23.04", "7 r . N D, N w' / 7 t, q / M' R x b q", "7 / r . N D, N w' / 7 / t, q / M' R x b q"),
 ("23.05", "c b? N", "c b N"), ("23.05", "g / L, V . g / PARA / H, / R m' N c b / g / L 6 N y b r .", "g L, V . g / PARA / H, R m' N c b / g L 6 N y b / r ."), ("23.06", "S? N w b? / 7 A C b / M' / R x 6 q", "s N w b / 7 / A C b / M' R x 6 q"),
 ("23.07", "M' / R w . N / n' R r . g D, / g i 6 R w b", "M' R w . N / n' R r . g / D, / g i 6 R w b"),
 ("23.09", "u b r u . n 6", "u b DR . n 6"), ("23.09", "g 3 . / V: q: / L' / PARA / c . s n 6 / M, N c, z 7 M' u . 3' s z 7", "g 3 . V: q: L' / PARA / c . s n 6 / M, N c, z / 7 / M' u . g / 3' s z / 7"),
 ("23.10", "R? / L' u: u . g / 3' s z", "L' u: u . g / 3' s z"), ("23.10", "a' q: w: j w' y' R 3' s z / c . S o N w b c 6 q", "a' q: w: j w' y' R / 3' s z / c . S o N w b / c 6 q"),
 ("23.12", "u'? 6 r u . n 6 / c, / g 3 . / V: . L'", "u 6 DR . n 6 / c, / g 3 . V: L'"), ("23.13", "7 D' u, N w' / 7 / A C b?", "7 / D' u, N w' / 7 / A C b"),
 ("23.14", "7 y' / a, j / L 6 i, z / c, y . N b? M? / e o y' / A w,", "7 y' a, j / L 6 i, z / c, / y . M b N / e o y' R w,"), ("23.15", "7 y, w, N w'", "7 / y, w, N w'"),
 ("23.16", "s N / W? 7 D, / n' A r, q", "s N W 7 D, / n' R r, q"), ("23.16", "L . r, N / r . g c b / r' N b u' / m 6 3, r . s N", "L . r, N r . g c b / z' M b u' / m 6 3, r . s N"), ("23.17", "7 m 6 3,", "7 / m 6 3,"),
 ("23.18", "H, R m' N c: / L b i, z / i' X n, u 6 / PARA y . / N . q N b / M . j 7 D . m .", "H, R m' N c: / L b i, z / i' X g n, u 6 / PARA / y . M . q M b / M . j / 7 / D . m ."), ("23.19", "7 r . N x b", "7 / r . N x b"),
 ("23.20", "i' X n, u 6 / PARA y . / N . q N b / A / g F' N r . q x b / m o K? e?", "i' X g n, u 6 / PARA / y . M . q M b / A / g / F' N r . q x b / m o E"),
 ("23.21", "s z / i, u, z / A / g a? 6 N y b / c, / 7 / V s q r' q / t, o? .", "s z / i, u, z / A / g L 6 N y b / c, / 7 V s q r' q / t, z ."), ("23.21", "7 y, w, N w'", "7 / y, w, N w'"),
 ("23.22", "i 6 A / a .", "i 6 R / a ."), ("23.23", "i, u b n b N r' / L, z", "i, u b / n b N r' L, z"), ("23.23", "i' X n, u 6 / D' t b M . j 7 r . s N w b", "i' X g n, u 6 / D' t b / M . j / 7 / r . s N w b"), ("23.24", "t, o? N w'", "t, e N w'"),
]
def main(raiz):
    ent = os.path.join(raiz, "transcripcion/apartado_lector_v1.txt")
    L = [l.rstrip("\n") for l in open(ent, encoding="utf8")]
    fallos = []
    for n, a, b in C:
        for k, l in enumerate(L):
            if l.startswith(n + " "):
                if a in l: L[k] = l.replace(a, b, 1)
                else: fallos.append((n, a))
    cab = ["# Copia de EDICION de las imagenes 14, 20 y 23 (2026-12-30). La genera analisis/edicion_apartado.py a partir de las copias ciegas.",
           "# Hecha a la vista, con la tabla ya conocida y despues de la prueba 1: NO sirve como prueba, solo para la lectura."]
    open(os.path.join(raiz, "transcripcion/apartado_edicion_v1.txt"), "w", encoding="utf8").write("\n".join(cab + [l for l in L if not l.startswith("#")]) + "\n")
    print("correcciones:", len(C), "sin aplicar:", fallos)
if __name__ == "__main__": main(sys.argv[1] if len(sys.argv) > 1 else ".")
