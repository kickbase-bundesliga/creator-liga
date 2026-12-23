# -*- coding: utf-8 -*-
"""Einmalig: Ligen des privaten Accounts auflisten (nur lesen) und fuer die gesuchte Liga
Manager, Logo und Eckdaten ausgeben. Aufruf: python scripts/liga_finden.py [Suchwort]"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kickbase import Api, bild_url, bild_laden, ORDNER  # noqa: E402

such = (sys.argv[1] if len(sys.argv) > 1 else "creator").lower()
api = Api("privat")
sel = api.get("/v4/leagues/selection")
ligen = sel.get("it") or sel.get("lis") or sel
print("Ligen des Accounts:")
treffer = []
for l in ligen:
    print("  %-10s %-45s cpi=%s" % (l.get("i"), l.get("n"), l.get("cpi")))
    if such in str(l.get("n", "")).lower():
        treffer.append(l)
for l in treffer:
    lid = l["i"]
    L = "/v4/leagues/%s" % lid
    print("\n=== %s (%s)" % (l.get("n"), lid))
    print("Felder selection:", json.dumps({k: v for k, v in l.items() if k in ("n", "i", "cpi", "f", "lpc", "mgc", "ia")}, ensure_ascii=False))
    ov = api.get(L + "/overview")
    print("overview keys:", sorted(ov.keys()))
    print("Logo/Bild:", ov.get("f") or l.get("f"), "| Saison/Spieltag:", ov.get("cpi"), ov.get("mdc") if "mdc" in ov else "")
    st = api.get(L + "/settings")
    print("settings:", json.dumps({k: v for k, v in st.items() if k not in ("us", "m")}, ensure_ascii=False)[:800])
    r = api.get(L + "/ranking")
    print("Manager (ranking):")
    for m in r.get("us") or []:
        print("  %-10s %-30s sp=%s" % (m.get("i"), m.get("n"), m.get("sp")))
    bild = ov.get("f") or l.get("f")
    if bild:
        os.makedirs(os.path.join(ORDNER, "liga", "bilder"), exist_ok=True)
        ziel = os.path.join(ORDNER, "liga", "bilder", "logo" + (os.path.splitext(bild_url(bild).split("?")[0])[1] or ".png"))
        print("Logo gespeichert:", bild_laden(bild_url(bild), ziel), "Bytes ->", ziel)
