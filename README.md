# AI Video Kamera Hareketleri

AI video üretiminde (text-to-video / image-to-video) kullanılabilecek **92 kamera hareketinin** Türkçe kataloğu. Her hareket için:

- ne yaptığı ve hangi duyguyu verdiği (Türkçe),
- modele doğrudan yapıştırılabilecek **İngilizce kamera promptu**,
- modellerin bu harekette en sık yaptığı hata ve onu önleyen ifade,
- kullanım etiketleri (ürün, gerilim, komedi, geçiş…).

> Promptlar İngilizce, çünkü video modellerinin çoğu kamera terimlerini İngilizce daha tutarlı yorumluyor.

## Kategoriler

| # | Kategori | Hareket | Dosya |
|---|---|---|---|
| 1 | Pan ve Tilt | 10 | [01-pan-tilt.md](docs/kategoriler/01-pan-tilt.md) |
| 2 | Zoom ve Lens | 11 | [02-zoom-lens.md](docs/kategoriler/02-zoom-lens.md) |
| 3 | Dolly ve Takip | 18 | [03-dolly-track.md](docs/kategoriler/03-dolly-track.md) |
| 4 | Fiziksel Hareketler | 16 | [04-fiziksel.md](docs/kategoriler/04-fiziksel.md) |
| 5 | Elde ve Gövdeye Bağlı | 8 | [05-el-govde.md](docs/kategoriler/05-el-govde.md) |
| 6 | Vinç, Drone ve Havadan | 12 | [06-vinc-drone.md](docs/kategoriler/06-vinc-drone.md) |
| 7 | Araç Çekimleri | 4 | [07-arac.md](docs/kategoriler/07-arac.md) |
| 8 | Özel Efektler | 13 | [08-ozel.md](docs/kategoriler/08-ozel.md) |

Tüm liste tek tabloda: [docs/HAREKETLER.md](docs/HAREKETLER.md)

Nasıl iyi kamera promptu yazılır: **[docs/prompt-rehberi.md](docs/prompt-rehberi.md)**

## Tarayıcıda gez

**Canlı site: https://eminbingul25.github.io/ai-kamera-hareketleri/**

Kategoriye göre filtreleme, arama ve tek tıkla prompt kopyalama. Aynı sayfa yerelde [`docs/index.html`](docs/index.html) olarak da açılabilir.

## Komut satırından prompt üret

```bash
# Tüm hareketleri listele
python scripts/prompt.py --list

# Etikete ya da ada göre ara
python scripts/prompt.py --ara ürün

# Tam prompt üret
python scripts/prompt.py orbit-clockwise \
  --subject "a matte black wireless speaker on a stone plinth" \
  --look "studio lighting, soft rim light, dark grey backdrop" \
  --scene "a minimalist product studio"
```

## Klasör yapısı

```
data/
  kategoriler.json         8 kategori
  kamera-hareketleri.json  92 hareket (tek doğruluk kaynağı)
docs/
  prompt-rehberi.md        prompt yazma rehberi (elle yazılmış)
  HAREKETLER.md            üretilir
  kategoriler/*.md         üretilir
  index.html               üretilir
scripts/
  build.py                 veriyi doğrular, docs/ klasörünü üretir
  prompt.py                komut satırı prompt oluşturucu
  viewer_template.html     index.html şablonu
```

## Hareket eklemek ya da düzeltmek

1. `data/kamera-hareketleri.json` dosyasını düzenleyin. Her kayıtta `id, en, tr, kategori, aciklama, etki, etiketler, prompt, dikkat` alanları zorunlu; `sure` isteğe bağlı. `prompt` içinde `{subject}` yer tutucusu bulunmalı.
2. `python scripts/build.py` çalıştırın. Betik veriyi doğrular ve `docs/` altındaki üretilmiş dosyaları yeniler.
3. Yalnızca doğrulamak için: `python scripts/build.py --check`

## Kaynak

Hareket listesi ve kategori düzeni, OpenDirector'ın [Every Camera Movement for AI Video](https://opendirector.co/learn/camera-movements-for-ai-video-prompts/) dersi incelenerek hazırlandı. Hareket adları standart sinema terminolojisidir; açıklamalar, örnek promptlar ve ipuçları bu depo için özgün olarak yazılmıştır ve kaynağın metnini kopyalamaz.

Kaynak sayfa kamera **hareketlerini** kapsar. Kamera **açıları** (alçak açı, kuş bakışı vb.) ve lensler o kursun ayrı derslerindedir ve bu depoda yer almaz.
