#!/usr/bin/env python3
"""
SCA-LIGHT referans istemcisi: AT-BA121 tipi 4 kanalli Wi-Fi role karti, yerel TCP, ham HEX.

ONEMLI: Karta gonderilen komut "role kartina iletildi" demektir. Lambanin gercekten yandigi
OLCULMEZ (yardimci kontak/akim sensoru yok). EL-0-OTO secicinin konumu da bilinmez.
Arayuzde "son gonderilen komut" ile "fiziksel durum" ASLA ayni sey gibi gosterilmemelidir.

Port (8080) ve kartin cevap verip vermedigi ilanda DOGRULANMAMISTIR; pilot kartla test edilir.
Yalnizca standart kutuphane kullanir (Python 3.8+).
"""
import argparse, json, socket, sys, time, threading
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path

START = 0xA0


def frame(channel: int, on: bool) -> bytes:
    """A0 <kanal> <01=AC|00=KAPAT> <toplam & 0xFF>. Ilandaki 8 komutla birebir uyumludur."""
    if channel not in (1, 2, 3, 4):
        raise ValueError("kanal 1..4 olmali")
    state = 1 if on else 0
    return bytes([START, channel, state, (START + channel + state) & 0xFF])


@dataclass
class Result:
    group: int
    command: str                 # "AC" | "KAPAT"
    status: str                  # GONDERILDI | ULASILAMADI | HATA
    detail: str = ""
    reply_hex: str = ""          # kart cevap verdiyse; vermezse bos (normal olabilir)
    time: str = ""


class Controller:
    def __init__(self, config_path, state_path=None, timeout=2.0, retries=2, gap=0.15):
        cfg = json.loads(Path(config_path).read_text(encoding="utf-8"))
        self.cards = cfg["cards"]
        self.groups = {g["id"]: g for g in cfg["groups"]}
        self.timeout, self.retries, self.gap = timeout, retries, gap
        self.state_path = Path(state_path) if state_path else None
        self._locks = {k: threading.Lock() for k in self.cards}   # bir kartla ayni anda tek baglanti
        self.last = {}

    def _send_once(self, card, payload):
        c = self.cards[card]
        with socket.create_connection((c["host"], c.get("port", 8080)), timeout=self.timeout) as s:
            s.settimeout(0.5)
            s.sendall(payload)
            try:
                return s.recv(64)
            except socket.timeout:
                return b""

    def set(self, group: int, on: bool) -> Result:
        g = self.groups[group]
        payload = frame(g["channel"], on)
        cmd = "AC" if on else "KAPAT"
        err = ""
        with self._locks[g["card"]]:
            for attempt in range(self.retries + 1):
                try:
                    reply = self._send_once(g["card"], payload)
                    r = Result(group, cmd, "GONDERILDI", reply_hex=reply.hex(" ").upper(),
                               time=datetime.now().isoformat(timespec="seconds"))
                    break
                except OSError as e:
                    err = f"{type(e).__name__}: {e}"
                    time.sleep(0.4 * (attempt + 1))
            else:
                r = Result(group, cmd, "ULASILAMADI", detail=err,
                           time=datetime.now().isoformat(timespec="seconds"))
            time.sleep(self.gap)   # kartin ardisik komutlari icin kisa bosluk (pilotta dogrula)
        self.last[group] = r
        self._save()
        return r

    def all(self, on: bool, delay=0.3):
        """Hepsini ac/kapat: kontaktor bobinlerinin ayni anda cekmemesi icin sirayla, aralikli."""
        out = []
        for gid in sorted(self.groups):
            out.append(self.set(gid, on))
            time.sleep(delay)
        return out

    def _save(self):
        if self.state_path:
            data = {str(k): {**asdict(v), "fiziksel_durum": "OLCULMUYOR"} for k, v in self.last.items()}
            self.state_path.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")


def label(r: Result) -> str:
    """Arayuz metni: dogrulanmamis seyi 'acik/kapali' diye gostermez."""
    if r.status == "GONDERILDI":
        return f"Grup {r.group}: son komut {r.command} (kart baglandi, {r.time[11:]}). Lamba durumu olculmuyor."
    return f"Grup {r.group}: komut GONDERILEMEDI - kart ulasilamiyor ({r.detail}). Gruba panodan EL ile kumanda edin."


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", default="config.json")
    ap.add_argument("--state", default="son_komutlar.json")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("set"); p.add_argument("group", type=int); p.add_argument("onoff", choices=["on", "off"])
    p = sub.add_parser("all"); p.add_argument("onoff", choices=["on", "off"]); p.add_argument("--delay", type=float, default=0.3)
    sub.add_parser("hex")
    a = ap.parse_args(argv)
    if a.cmd == "hex":
        for ch in (1, 2, 3, 4):
            print(ch, frame(ch, True).hex(" ").upper(), "|", frame(ch, False).hex(" ").upper())
        return 0
    c = Controller(a.config, a.state)
    res = [c.set(a.group, a.onoff == "on")] if a.cmd == "set" else c.all(a.onoff == "on", a.delay)
    for r in res:
        print(label(r))
    return 0 if all(r.status == "GONDERILDI" for r in res) else 2


if __name__ == "__main__":
    sys.exit(main())
