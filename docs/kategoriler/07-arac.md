# 7. Araç Çekimleri (Vehicles)

Kamera bir aracın üstüne, içine ya da onu izleyen başka bir araca bağlanır.

Bu kategoride **4** hareket var.

[← Tüm hareketler](../HAREKETLER.md)

## Araca sabit kamera — *Car grip*

`id: car-grip`

**Ne yapar:** Kamera aracın dışına (kaput, kapı, tekerlek yanı) sabitlenir.

**Etkisi:** Araç kahramandır; hız ve güç.

**Prompt (kamera bloğu):**

```text
Camera rigidly mounted on the [hood/door/near the wheel] of {subject}, the car's body steady in frame while the road blurs past.
```

**Dikkat:** Araç bükülebilir. "car shape unchanged, camera rigidly fixed" yazın.

Etiketler: `otomotiv` `enerji`

---

## Araç içi — *Buckle up*

`id: buckle-up`

**Ne yapar:** Kamera araç içinde yolculara bakacak biçimde sabit; dışarısı camlardan akar.

**Etkisi:** Yolculuk sohbeti, komedi, yol filmi.

**Prompt (kamera bloğu):**

```text
Camera fixed to the dashboard facing {subject} inside the car, faces steady, the street rushing past outside the windows.
```

**Dikkat:** Araç hareket etmiyor gibi görünebilir. Dışarıdaki akışı yazın.

Etiketler: `diyalog` `otomotiv` `komedi`

---

## Yol akışı — *Road rush*

`id: road-rush`

**Ne yapar:** Kamera yolun hemen üstünde çok hızlı ilerler; şerit çizgileri akar.

**Etkisi:** Saf hız hissi.

**Prompt (kamera bloğu):**

```text
Camera races inches above the asphalt at high speed behind {subject}, lane markings and lights streaking past.
```

**Dikkat:** Hız hissi kaybolabilir. "very fast, streaking lines" yazın.

Etiketler: `otomotiv` `enerji` `kanca`

---

## Araç kovalama — *Car chasing*

`id: car-chasing`

**Ne yapar:** Kamera başka bir araçtan, aynı hız ve mesafede bir aracı izler.

**Etkisi:** Takip, aksiyon, lansman.

**Prompt (kamera bloğu):**

```text
Tracking vehicle follows {subject} down [road] at the same speed and distance, the car holding its exact shape and colour.
```

**Dikkat:** Araç renk ya da şekil değiştirebilir. Aracı net tarif edin, kısa tutun.

Etiketler: `otomotiv` `aksiyon`

---
