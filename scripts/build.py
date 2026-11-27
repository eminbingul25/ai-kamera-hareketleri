"""Veriyi doğrular ve docs/ klasörünü JSON'dan yeniden üretir.

Kullanım:
    python scripts/build.py          # doğrula + üret
    python scripts/build.py --check  # yalnızca doğrula
"""
from __future__ import annotations

import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOCS = ROOT / "docs"
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ZORUNLU = ["id", "en", "tr", "kategori", "aciklama", "etki", "etiketler", "prompt", "dikkat"]
BEKLENEN_SAYI = 92


def yukle():
    kategoriler = json.loads((DATA / "kategoriler.json").read_text(encoding="utf-8"))
    hareketler = json.loads((DATA / "kamera-hareketleri.json").read_text(encoding="utf-8"))
    return sorted(kategoriler, key=lambda k: k["sira"]), hareketler


def dogrula(kategoriler, hareketler) -> list[str]:
    hatalar = []
    kat_idler = {k["id"] for k in kategoriler}
    gorulen = set()
    for i, h in enumerate(hareketler):
        etiket = h.get("id", f"#{i}")
        for alan in ZORUNLU:
            if not h.get(alan):
                hatalar.append(f"{etiket}: '{alan}' alanı eksik")
        if h.get("id") in gorulen:
            hatalar.append(f"{etiket}: id tekrar ediyor")
        gorulen.add(h.get("id"))
        if h.get("kategori") not in kat_idler:
            hatalar.append(f"{etiket}: bilinmeyen kategori '{h.get('kategori')}'")
        if "{subject}" not in h.get("prompt", ""):
            hatalar.append(f"{etiket}: prompt içinde {{subject}} yer tutucusu yok")
    if len(hareketler) != BEKLENEN_SAYI:
        hatalar.append(f"{len(hareketler)} hareket var, {BEKLENEN_SAYI} bekleniyordu")
    return hatalar


def kategori_md(kat, hareketler) -> str:
    satirlar = [f"# {kat['sira']}. {kat['ad']} ({kat['en']})", "", kat["ozet"], "",
                f"Bu kategoride **{len(hareketler)}** hareket var.", "",
                "[← Tüm hareketler](../HAREKETLER.md)", ""]
    for h in hareketler:
        satirlar += [
            f"## {h['tr']} — *{h['en']}*",
            "",
            f"`id: {h['id']}`" + (f" · **Süre:** {h['sure']}" if h.get("sure") else ""),
            "",
            f"**Ne yapar:** {h['aciklama']}",
            "",
            f"**Etkisi:** {h['etki']}",
            "",
            "**Prompt (kamera bloğu):**",
            "",
            "```text",
            h["prompt"],
            "```",
            "",
            f"**Dikkat:** {h['dikkat']}",
            "",
            "Etiketler: " + " ".join(f"`{e}`" for e in h["etiketler"]),
            "",
            "---",
            "",
        ]
    return "\n".join(satirlar)


def dizin_md(kategoriler, gruplar) -> str:
    toplam = sum(len(v) for v in gruplar.values())
    satirlar = ["# Tüm Kamera Hareketleri", "",
                f"Toplam **{toplam}** hareket, {len(kategoriler)} kategori.",
                "Bu dosya `scripts/build.py` tarafından üretilir; elle düzenlemeyin.", ""]
    for kat in kategoriler:
        dosya = f"kategoriler/{kat['sira']:02d}-{kat['id']}.md"
        satirlar += [f"## [{kat['sira']}. {kat['ad']}]({dosya})", "",
                     "| Türkçe | İngilizce | ID | Etki |", "|---|---|---|---|"]
        for h in gruplar[kat["id"]]:
            satirlar.append(f"| {h['tr']} | {h['en']} | `{h['id']}` | {h['etki']} |")
        satirlar.append("")
    return "\n".join(satirlar)


def html_sayfa(kategoriler, hareketler) -> str:
    veri = json.dumps({"kategoriler": kategoriler, "hareketler": hareketler}, ensure_ascii=False)
    veri = veri.replace("</", "<\\/")
    sablon = (ROOT / "scripts" / "viewer_template.html").read_text(encoding="utf-8")
    return sablon.replace("/*__DATA__*/null", veri)


def main():
    kategoriler, hareketler = yukle()
    hatalar = dogrula(kategoriler, hareketler)
    if hatalar:
        print("Doğrulama başarısız:")
        for h in hatalar:
            print("  -", h)
        sys.exit(1)
    print(f"Doğrulama tamam: {len(hareketler)} hareket, {len(kategoriler)} kategori.")
    if "--check" in sys.argv:
        return

    gruplar = {k["id"]: [h for h in hareketler if h["kategori"] == k["id"]] for k in kategoriler}
    kat_dir = DOCS / "kategoriler"
    kat_dir.mkdir(parents=True, exist_ok=True)
    for kat in kategoriler:
        yol = kat_dir / f"{kat['sira']:02d}-{kat['id']}.md"
        yol.write_text(kategori_md(kat, gruplar[kat["id"]]), encoding="utf-8")
    (DOCS / "HAREKETLER.md").write_text(dizin_md(kategoriler, gruplar), encoding="utf-8")
    (DOCS / "index.html").write_text(html_sayfa(kategoriler, hareketler), encoding="utf-8")
    print("docs/ yeniden üretildi.")


if __name__ == "__main__":
    main()
