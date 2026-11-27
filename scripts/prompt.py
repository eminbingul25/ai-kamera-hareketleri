"""Bir kamera hareketinden tam bir video promptu üretir.

Örnekler:
    python scripts/prompt.py --list
    python scripts/prompt.py --list --kategori zoom-lens
    python scripts/prompt.py --ara orbit
    python scripts/prompt.py dolly-in --subject "a barista pouring latte art" \
        --look "35mm, warm morning window light, shallow depth of field" \
        --scene "a small neighbourhood coffee shop"
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def yukle():
    return json.loads((ROOT / "data" / "kamera-hareketleri.json").read_text(encoding="utf-8"))


def main():
    p = argparse.ArgumentParser(description="AI video için kamera hareketi promptu oluşturucu")
    p.add_argument("id", nargs="?", help="Hareket id'si (ör. dolly-in)")
    p.add_argument("--subject", default="the subject", help="Özne (İngilizce önerilir)")
    p.add_argument("--look", default="", help="Görünüm: kamera, lens, ışık, renk")
    p.add_argument("--scene", default="", help="Mekan ve eylem")
    p.add_argument("--list", action="store_true", help="Hareketleri listele")
    p.add_argument("--kategori", help="--list ile kategori filtresi")
    p.add_argument("--ara", help="Ad, id veya etikette ara")
    a = p.parse_args()

    hareketler = yukle()

    if a.list or a.ara:
        q = (a.ara or "").lower()
        for h in hareketler:
            if a.kategori and h["kategori"] != a.kategori:
                continue
            metin = " ".join([h["id"], h["en"], h["tr"], *h["etiketler"]]).lower()
            if q and q not in metin:
                continue
            print(f"{h['id']:<24} {h['tr']}  ({h['en']})")
        return

    if not a.id:
        p.print_help()
        sys.exit(1)

    h = next((x for x in hareketler if x["id"] == a.id), None)
    if h is None:
        print(f"'{a.id}' bulunamadı. --list ile mevcut id'lere bakın.")
        sys.exit(1)

    kamera = h["prompt"].replace("{subject}", a.subject)
    parcalar = []
    if a.look:
        parcalar.append(f"Look: {a.look}.")
    if a.scene:
        parcalar.append(f"Scene: {a.scene}.")
    parcalar.append(f"Subject: {a.subject}.")
    parcalar.append(f"Camera ({h['en']}): {kamera}")
    if h.get("sure"):
        parcalar.append(f"Timing: {h['sure'].replace('sn', 's')}.")
    print("\n".join(parcalar))
    print(f"\n# Dikkat: {h['dikkat']}", file=sys.stderr)


if __name__ == "__main__":
    main()
