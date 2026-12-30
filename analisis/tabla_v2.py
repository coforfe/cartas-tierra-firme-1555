#!/usr/bin/env python3
"""Tabla v2 (edicion): la v1, cerrada y sin tocar, mas tres signos vistos al leer las cartas 4 y 5.
La prueba en lo apartado se hizo con la v1, no con esta. Lo nuevo lleva la marca "2".

Tabla v1 de las cartas 2 a 5 (AGI, INDIFERENTE,737,N.171). Ajustada solo con las imagenes 5, 6, 9, 10 y 11.

Partida: la clave que publico WAINUT (lccompany) para la carta 1 (12-11-2026).
Origen de cada valor: "W" = ya estaba en su clave; "N" = se añade o se corrige aqui.
Marcas: ' punto encima = +a;  , punto debajo = +e;  : dos puntos = el signo entero no vale nada (nulo).
En la clave de WAINUT los dos puntos encima valian +a: aqui se corrige.
"""
TABLA = {
    # signo: (valor, origen, forma)
    "g": ("a", "W", "g corriente"),
    "G": ("a", "N", "n unida a una s larga (nſ)"),
    "s": ("e", "W", "s baja; a veces con dos puntos a su izquierda"),
    ".": ("i", "W", "punto suelto a media altura"),
    "A": ("o", "W", "a y g unidas (aʒ), sin dos puntos"),
    "6": ("o", "N", "sigma, trazo superior hacia la derecha"),
    "b": ("o", "N", "b de asta alta"),
    "o": ("u", "W", "o"),
    "U": ("u", "N", "epsilon alta unida a g"),
    "a": ("b", "W", "a"),
    "B": ("b", "N", "u unida a una s larga"),
    "r": ("c", "W", "r o v pequeña"),
    "x": ("c", "W", "x o r redonda"),
    "K": ("ç", "N", "k invertida o doblada"),
    "C": ("ch", "N", "a y g de cola abierta, unidas"),
    "c": ("d", "W", "c"),
    "4": ("f", "W", "4"),
    "S": ("f", "N", "s mas alta y tendida"),
    "n": ("g", "W", "n"),
    "H": ("h", "N", "g de lazo inferior cerrado"),
    "e": ("j", "N", "e; la jota o i larga («vejnte», «Juan»)"),
    "L": ("l", "W", "lambda con punto"),
    "j": ("l", "W", "c vuelta"),
    "V": ("ll", "N", "v cerrada o doble v pequeña"),
    "m": ("n", "W", "m"),
    "N": ("n", "W", "o y r redonda unidas, abiertas"),
    "M": ("m", "N", "o y r redonda unidas, con lazo final"),
    "E": ("ñ", "N", "d y e unidas"),
    "i": ("p", "W", "i"),
    "D": ("qu", "W", "d redonda"),
    "u": ("r", "W", "u"),
    "R": ("r", "W", "lambda y g unidas"),
    "W": ("rr", "N", "omega ancha"),
    "q": ("s", "W", "q"),
    "y": ("s", "W", "y larga"),
    "X": ("s", "N", "x, u y arco encima"),
    "w": ("t", "W", "omega"),
    "t": ("tr", "N", "rho con rabo"),
    "3": ("v", "W", "3 o z con rabo"),
    "Q": ("x", "N", "o con rabo («troxo», «dexan»)"),
    "7": ("y", "W", "7"),
    "z": ("z", "N", "theta"),
    "P": ("pl", "N", "lambda cruzada"),
    "F": ("fr", "N", "p de asta cruzada"),
    "T": ("pr", "N", "x cruzada en la base"),
    "DR": ("dr", "2", "r y u juntas («Pedro», «Rodriguez», «valdran»)"),
    "Y": ("y", "2", "trazo alto unido a una v; y consonante («Montemayor», «ya», «trayendo»)"),
    "J": ("x", "2", "epsilon con rabo («Xerez»)"),
    "CR": ("cr", "N", "a y u unidas"),
    "CL": ("cl", "N", "a y lambda unidas"),
    "GR": ("gr", "N", "c con rabo (una sola vez)"),
    "GL": ("gl", "N", "lambda en «Inglaterra» (una sola vez)"),
}
PALABRAS = {
    "PARA": ("para", "N", "g grande unida a o"),
    "VM": ("V. M.", "N", "b y o con raya encima; vuestra majestad o alteza"),
    "DUC": ("ducado", "N", "f cruzada e i; seguida de q, ducados"),
    "c a": ("dicho", "N", "c y a; seguidos de q, dichos"),
}
# Unica excepcion vista a la regla de los nulos: c con dos puntos delante de R, tres veces de tres, lee «da» («dar»).
EXCEPCIONES = {"c:": "da"}
# En la edicion la excepcion se aplica solo delante de R (en «didaego», «cadapitulos», «dajndias» el signo esta anulado).
SOLO_ANTE_R = True
