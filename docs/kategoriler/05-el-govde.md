# 5. Elde ve Gövdeye Bağlı (Handheld and body-mounted)

Kamerayı bir insan taşır ya da kameraman/oyuncu bedenine bağlıdır; doğal salınım veya yüzer gibi akıcılık verir.

Bu kategoride **8** hareket var.

[← Tüm hareketler](../HAREKETLER.md)

## Elde çekim — *Handheld shot*

`id: handheld`

**Ne yapar:** Kamerayı bir insan tutuyormuş gibi doğal salınım ve küçük düzeltmeler.

**Etkisi:** Samimiyet, gerçeklik, belgesel ve UGC hissi.

**Prompt (kamera bloğu):**

```text
Handheld camera with gentle natural sway and small breathing corrections, as if a friend is filming {subject}.
```

**Dikkat:** Aşırı titrek olabilir. "gentle sway, not shaky" yazın.

Etiketler: `ugc` `belgesel` `diyalog`

---

## Gövdeye bağlı (Snorricam) — *Body-mounted (Snorricam)*

`id: snorricam`

**Ne yapar:** Kamera kişinin gövdesine bağlı ve yüzüne bakar; kişi kadrajda sabit, dünya arkada savrulur.

**Etkisi:** Panik, sarhoşluk, kopukluk.

**Prompt (kamera bloğu):**

```text
Camera rigged to {subject}'s chest facing their face; their face stays locked in the same place in frame while the world swings and lurches behind them as they move.
```

**Dikkat:** Yüz kadrajda kayabilir. "face fixed in frame" yazın.

Etiketler: `panik` `müzik-klibi` `enerji`

---

## Steadicam — *Steadicam*

`id: steadicam`

**Ne yapar:** Bir kişi tarafından taşınan, odalar arasında yüzer gibi akan takip.

**Etkisi:** Sürükleyici, akıcı mekan dolaşımı.

**Prompt (kamera bloğu):**

```text
Smooth floating Steadicam follows {subject} from [room A] into [room B], gliding without any bumps.
```

**Dikkat:** Uzun yürüyüşte mekanlar dönüşebilir. Her mekanı adlandırın, süreyi kısa tutun.

Etiketler: `yürüyüş` `mekan` `dram`

---

## Gimbal çekimi — *Gimbal shot*

`id: gimbal`

**Ne yapar:** Taşınan ama düz ve dengeli; merdivende bile hızlı ve akıcı.

**Etkisi:** Modern vlog, etkinlik, yaşam tarzı.

**Prompt (kamera bloğu):**

```text
Stabilised gimbal shot moving with {subject}, horizon level and motion smooth yet natural, even as they [action, e.g. run down stairs].
```

**Dikkat:** Ya titrek ya da robotik olabilir. "smooth but natural" yazın.

Etiketler: `ugc` `yürüyüş` `etkinlik`

---

## Gezinen kamera — *Wandering*

`id: wandering`

**Ne yapar:** Kamera köşeleri arayarak süzülür ve sonunda bir özneye yerleşir.

**Etkisi:** Keşif, gizem, korku.

**Prompt (kamera bloğu):**

```text
Camera drifts slowly and curiously around [the space], lingering on corners, before finally settling on {subject}.
```

**Dikkat:** Hiç yerleşmeyebilir. "finally comes to rest on" yazın.

Etiketler: `gizem` `korku` `keşif`

---

## Koreografik kamera — *Choreo*

`id: choreo`

**Ne yapar:** Kamera, performansçıların hareketleriyle ritim içinde hareket eder.

**Etkisi:** Dans, müzik klibi, konser enerjisi.

**Prompt (kamera bloğu):**

```text
Camera moves in sync with {subject}'s dance: [move 1], then [move 2], then [move 3], each camera swing landing on the beat.
```

**Dikkat:** Senkron kaybolabilir. Uzun bir rutin yerine 2-3 basit hareket yazın.

Etiketler: `müzik-klibi` `enerji` `dans`

---

## Kafa takibi — *Head tracking*

`id: head-tracking`

**Ne yapar:** Kamera başla birlikte döner; yüz sabit kalırken oda savrulur.

**Etkisi:** Panik, aniden dönme, öznel deneyim.

**Prompt (kamera bloğu):**

```text
Camera locked to {subject}'s head, turning exactly with it; the face remains centred and still while the room whips around behind.
```

**Dikkat:** Yüz kayabilir. "face locked in centre of frame" yazın.

Etiketler: `panik` `pov`

---

## Kilitli — *Locked-on*

`id: locked-on`

**Ne yapar:** Kamera tek bir nesneye ya da yüze kilitlenir; etraftaki dünya hızla akar.

**Etkisi:** Ürünü hareket halindeyken sabit ve net göstermek.

**Prompt (kamera bloğu):**

```text
Camera locked onto {subject}, which stays perfectly still and unchanged in frame while everything around it rushes and blurs.
```

**Dikkat:** Nesne titreyebilir ya da değişebilir. "steady and unchanged in frame" yazın.

Etiketler: `ürün` `spor` `enerji`

---
