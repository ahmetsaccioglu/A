#!/usr/bin/env python3
"""Sahte kartla istemciyi sinar: dogru baytlar gidiyor mu, kart kapaliyken hata dogru gorunuyor mu."""
import socket, threading, json, tempfile, os, sys
from scalight_role import Controller, frame, label

# 1) Ilandaki 8 komutla birebir
expected = {(1,1):"A0 01 01 A2",(1,0):"A0 01 00 A1",(2,1):"A0 02 01 A3",(2,0):"A0 02 00 A2",
            (3,1):"A0 03 01 A4",(3,0):"A0 03 00 A3",(4,1):"A0 04 01 A5",(4,0):"A0 04 00 A4"}
for (ch, st), hx in expected.items():
    assert frame(ch, bool(st)).hex(" ").upper() == hx, (ch, st)
print("OK: 8 komut ilandaki tabloyla ayni")

got = []
srv = socket.socket(); srv.bind(("127.0.0.1", 0)); srv.listen(5); port = srv.getsockname()[1]
def serve():
    while True:
        try: c, _ = srv.accept()
        except OSError: return
        with c:
            got.append(c.recv(16))
threading.Thread(target=serve, daemon=True).start()
cfg = {"cards": {"K1": {"host": "127.0.0.1", "port": port}, "K2": {"host": "127.0.0.1", "port": 1}},
       "groups": [{"id": 1, "card": "K1", "channel": 1}, {"id": 5, "card": "K2", "channel": 1}]}
p = os.path.join(tempfile.mkdtemp(), "c.json"); json.dump(cfg, open(p, "w"))
c = Controller(p, timeout=0.5, retries=1, gap=0)
r = c.set(1, True); print(label(r)); assert r.status == "GONDERILDI" and got[-1] == bytes([0xA0,1,1,0xA2])
r = c.set(1, False); assert got[-1] == bytes([0xA0,1,0,0xA1])
r = c.set(5, True); print(label(r)); assert r.status == "ULASILAMADI"   # kart kapali -> hata gorunur
print("OK: baglanti hatasi kullaniciya 'GONDERILEMEDI' olarak cikiyor")
