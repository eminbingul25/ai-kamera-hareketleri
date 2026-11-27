# Kamera Hareketi Prompt Rehberi

AI video modellerine "sinematik kamera hareketi" demek neredeyse hiçbir şey söylemez. Model tahmin eder ve genelde yavaş bir yaklaşma (push-in) üretir. İyi sonuç için hareketi **adıyla**, **hızıyla** ve **nerede bittiğiyle** anlatın.

## 1. Promptu üç bloğa ayırın

| Sıra | Blok | İçerik |
|---|---|---|
| 1 | **Görünüm** | Kamera/film tipi, lens, ışık, renk paleti |
| 2 | **Sahne ve özne** | Kim/ne, nerede, ne yapıyor |
| 3 | **Kamera bloğu** | Yalnızca kameranın ne yaptığı |

Kamera bloğunu ayrı tutmanın faydası: sahneyi yeniden yazmadan hareketi değiştirebilirsiniz. Bu depodaki her `prompt` alanı tam olarak bu üçüncü bloktur.

## 2. Kamera bloğunun beş parçası

1. **Hareketin adı** — `dolly in`, `orbit`, `crash zoom`…
2. **Fiziksel olarak ne olduğu** — Kamera mı hareket ediyor, yalnızca lens mi? Dönüyor mu, kayıyor mu?
3. **Hız** — Hızlı hareketlerde süre verin: `under 1 second`, `over 3 to 4 seconds`.
4. **Kadrajda sabit kalan şey** — Hareket boyunca net ve okunur kalması gereken özne.
5. **Bitiş karesi** — Kameranın tam olarak nerede durduğu. Bu yazılmazsa model ya erken durur ya da fazla gider.

## 3. En sık karışan çiftler

| İstediğiniz | Modelin yanlışlıkla yaptığı | Önleyen ifade |
|---|---|---|
| Dolly in / out | Zoom | `physically moves forward, not a zoom` |
| Zoom | Dolly (kamera yürür) | `camera body still, zoom only` |
| Pan | Truck (yana kayma) | `rotates in place, does not slide` |
| Truck / slider | Pan (dönme) | `slides sideways, does not rotate` |
| Pedestal up/down | Tilt | `whole camera rises, angle stays level` |
| Tilt up/down | Pedestal | `only tilts, camera position unchanged` |
| Camera roll | Orbit | `image rotates around the lens axis` |
| Lazy Susan | Orbit | `camera does not move, only the object turns` |

## 4. Genel kurallar

- **Bir planda tek hareket.** İki hareketi birleştirmek istiyorsanız sırayla yazın ve ikisini de kısa tutun.
- **Olmaması gerekeni de yazın:** `no shake`, `camera not turning`, `same face throughout`.
- **Tekniği değil sonucu anlatın.** Dolly zoom için "yüz aynı boyda kalır, arka plan esner" demek, "dolly zoom" demekten daha iyi çalışır.
- **Derinlik için ön plan nesnesi verin.** Slider, parallax ve push past hareketleri ön planda bir nesne olmadan düz görünür.
- **Yönü her zaman yazın.** Özellikle whip pan'larda ve zoom out'ta (`zoom OUT`).
- **Özel efektleri idareli kullanın.** Dolly zoom, crash zoom, earth zoom out gibi hareketler bir videoda bir kez etkilidir.
- **UGC'de büyük hareketten kaçının.** Büyük kamera hareketleri kullanıcı içeriğini reklam gibi gösterir; elde çekim ya da sabit çekim tercih edin.

## 5. Tam bir prompt örneği

```text
Look: shot on 35mm, soft overcast daylight, muted teal and amber palette, shallow depth of field.
Scene: a ceramicist at a pottery wheel in a cluttered workshop, hands shaping wet clay.
Camera (Slider right): Slow, short slider move to the right, only a few centimetres,
with a shelf of drying bowls close to the lens and the ceramicist behind it, creating gentle parallax.
The ceramicist's hands stay sharp and centred. Ends on a clean view of the spinning bowl.
```

Aynı sahneyi `scripts/prompt.py` ile üretmek için:

```bash
python scripts/prompt.py slider-right \
  --subject "the ceramicist shaping clay on a pottery wheel" \
  --look "35mm, soft overcast daylight, muted teal and amber, shallow depth of field" \
  --scene "a cluttered pottery workshop"
```

## 6. Hangi duyguya hangi hareket?

| Duygu / amaç | Önerilen hareketler |
|---|---|
| Yakınlık, duygusal an | push-in, slow-zoom-in, eyes-in |
| Gerilim, tedirginlik | dutch-roll, follow-shot, dolly-zoom, wandering |
| Komedi, tepki | crash-zoom-in, yo-yo-zoom, whip-pan-right |
| Güç, kahraman girişi | hero-cam, tilt-up, pedestal-up |
| Yalnızlık, kapanış | pull-out, super-dolly-out, crane-over-head, drone-pull-back |
| Ürün tanıtımı | orbit-clockwise, lazy-susan, 3d-rotation, slider-right, robo-arm |
| UGC / doğal içerik | handheld, static-shot, reverse-tracking |
| Hız, enerji | side-tracking, road-rush, fpv-drone, bolt-cam |
| Sahne geçişi | whip-pan-left, pass-through, flying-transition, infinite-zoom |
