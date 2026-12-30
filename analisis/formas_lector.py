#!/usr/bin/env python3
"""Nombres neutros para el lector ciego y vuelta a los signos de la tabla."""
NEUTRO = {"g":"g","G":"ns","s":"s",".":".","A":"ag","6":"6","b":"b","o":"o","U":"Eg","a":"a","B":"us","r":"v","x":"x","K":"K","C":"aH","c":"c","4":"4","S":"S","n":"n",
 "H":"H","e":"e","L":"L","j":")","V":"vv","m":"m","N":"or","M":"ol","E":"de","i":"i","D":"D","u":"u","R":"Lg","W":"WW","q":"q","y":"y","X":"xu","w":"w","t":"p","3":"3",
 "Q":"Q","7":"7","z":"0","P":"+L","F":"+p","T":"+x","CR":"au","CL":"aL","GR":"cv","GL":"L","PARA":"go","VM":"bo","DUC":"fi"}
VUELTA = {v: k for k, v in NEUTRO.items() if k != "GL"}
def ida(t):
    d = t.endswith("?"); t = t.rstrip("?"); m = t[-1] if t[-1] in "',:" and len(t) > 1 else ""; b = t[:-1] if m else t
    return NEUTRO[b] + m + ("?" if d else "")
def vuelta(t):
    d = t.endswith("?"); t = t.rstrip("?"); m = t[-1] if t[-1] in "',:" and len(t) > 1 else ""; b = t[:-1] if m else t
    return ("#" if b not in VUELTA else VUELTA[b] + m) + ("?" if d else "")
