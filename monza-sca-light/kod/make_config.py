#!/usr/bin/env python3
"""20 grup -> 5 kart x 4 kanal esleme tablosu, config.example.json ve gruplar.csv uretir."""
import json, csv
from scalight_role import frame
names = ["Şerit %d" % i for i in range(1, 11)] + ["Spot %d" % i for i in range(1, 6)] + ["Diğer %d" % i for i in range(1, 6)]
cards = {f"K{k}": {"host": f"192.168.1.{200+k}", "port": 8080} for k in range(1, 6)}
groups = []
for n in range(1, 21):
    groups.append({"id": n, "name": names[n-1], "card": f"K{(n-1)//4+1}", "channel": (n-1) % 4 + 1})
json.dump({"_not": "IP adresleri ve port ORNEKTIR; modemden gercek IP'yi yazin, portu pilot kartta dogrulayin.",
           "cards": cards, "groups": groups}, open("config.example.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open("gruplar.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["Grup", "Ad (ornek)", "Kart", "Kanal", "AC (HEX)", "KAPAT (HEX)"])
    for g in groups:
        w.writerow([g["id"], g["name"], g["card"], g["channel"],
                    frame(g["channel"], True).hex(" ").upper(), frame(g["channel"], False).hex(" ").upper()])
print("tamam")
