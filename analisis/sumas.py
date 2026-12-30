#!/usr/bin/env python3
"""Suma las partidas leidas en las cartas 4 y 5 y las compara con los totales que da el propio texto (lectura con la tabla v2).
Las cantidades estan pasadas a mano desde la lectura; entre parentesis, imagen y linea donde acaba cada una."""
import json, sys, os
carta4 = {"depositos (13.06)":8467189,"virrey del Peru (13.07)":6000000,"armada de Pexeon, 2.000 ducados (13.09)":750000,"armada de Mendirichaga (13.11)":560000,
 "doce naos de Pexeon (13.14)":4500000,"cuatro naos de Mendirichaga (13.16)":1500000,"Malaga (13.18)":7500000,"situados (13.21)":750000,"correos, 2.000 ducados (13.23)":750000,
 "Rio de la Plata, 4.000 ducados (13.26)":1500000,"Santo Domingo, 27.000 ducados (13.29)":10125000,"religiosos, 2.000 ducados (14.08)":750000,"oidores, 2.000 ducados (14.10)":750000,"averias (14.13)":3500000}
margen4 = {"al margen de la 14, a don Alvaro de Bazan: 10.000 ducados (la palabra «diez» esta cortada; inferido)":3750000,"al margen de la 14, a don Luis de Carvajal: 10.000 ducados":3750000}
pesos5 = {17:[1860,250,790,378,825,5950,603,3007,241],18:[100,1700,2222,1523,1000,910,418,215,1621,2449,1983,1306,278,727,1032],
 19:[3992,2014,393,139,400,166,226,302,122,480,1429,1300,278,1490,973,133],20:[734,389,459,1038,737,501,1456,180,528,500,626,532],
 21:[232,3030,203,296,152,254,1457,1438],22:[747,727,1130,1560,138,2023,2101,220,187,759,500,200],23:[804,2009,1448,970,991,1505,370,1000,4132],
 24:[2018,723,1054,509,674,342,908,828,1567,499,306,735,377]}
marcos5 = {"17.13":150,"17.14":62,"18.03":340,"20.25":110,"21.10":405,"21.11":215,"23.04":153,"23.06":108}
r = {"carta 4": {"suma de las partidas del texto":sum(carta4.values()),"con las dos notas al margen":sum(carta4.values())+sum(margen4.values()),"total que da el texto (14.14-14.15)":54902189,
  "se descuentan (14.16)":1092314,"queda, segun el texto (14.20-14.22)":53809875},
 "carta 5, pesos": {"por imagen":{k:sum(v) for k,v in pesos5.items()},"partidas":sum(len(v) for v in pesos5.values()),"suma":sum(map(sum,pesos5.values())),"total que da el texto (24.25)":94248},
 "carta 5, marcos de plata": {"suma":sum(marcos5.values()),"total que da el texto (24.27)":1553}}
r["carta 5, pesos"]["diferencia"]=94248-r["carta 5, pesos"]["suma"]; r["carta 5, marcos de plata"]["diferencia"]=1553-r["carta 5, marcos de plata"]["suma"]
json.dump(r,open(os.path.join(sys.argv[1] if len(sys.argv)>1 else ".","resultados/sumas_v1.json"),"w",encoding="utf8"),ensure_ascii=False,indent=1); print(json.dumps(r,ensure_ascii=False,indent=1))
