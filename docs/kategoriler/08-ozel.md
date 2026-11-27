# 8. Özel Efektler (Specials)

Göze batan efekt çekimleri. Bir videoda en fazla bir kez ve bir amaçla kullanın.

Bu kategoride **13** hareket var.

[← Tüm hareketler](../HAREKETLER.md)

## Birinci şahıs (POV) — *First-person view*

`id: first-person`

**Ne yapar:** Karakterin gözünden, göz hizasında; referans için eller görünür.

**Etkisi:** İzleyiciyi karakterin yerine koyar.

**Prompt (kamera bloğu):**

```text
First-person point of view at eye height, exactly two hands visible, [action, e.g. opening a door] and moving toward {subject}.
```

**Dikkat:** Fazladan el ya da tuhaf parmaklar çıkabilir. "exactly two hands" yazın, eylemi basit tutun.

Etiketler: `pov` `ugc` `ürün`

---

## Tilt-shift (minyatür) — *Tilt-shift*

`id: tilt-shift`

**Ne yapar:** Yüksek açı, ince bir keskin şerit, üst ve altı bulanık; sahne oyuncak maket gibi görünür.

**Etkisi:** Sevimli, stilize şehir görüntüsü.

**Prompt (kamera bloğu):**

```text
High-angle view of {subject} with a tilt-shift lens: a narrow horizontal band in sharp focus, top and bottom heavily blurred, saturated colours, looking like a miniature model.
```

**Dikkat:** Sadece bulanık görünebilir. Yüksek açı ve canlı renk ekleyin.

Etiketler: `şehir` `stilize`

---

## Sonsuz zoom — *Infinite zoom*

`id: infinite-zoom`

**Ne yapar:** Merkeze kesintisiz zoom; içinden yeni bir dünya doğar.

**Etkisi:** Hayal gücü, sürreal geçiş.

**Prompt (kamera bloğu):**

```text
One continuous, never-ending zoom into the centre of {subject} until [a new world] emerges and fills the frame, no cuts.
```

**Dikkat:** Akmak yerine zıplayabilir. "one continuous zoom, no cuts" yazın.

Etiketler: `geçiş` `sürreal` `kanca`

---

## Dünya'ya zoom out — *Earth zoom out*

`id: earth-zoom-out`

**Ne yapar:** Bir sokaktan gezegen ölçeğine hızla uzaklaşma; başlangıç noktası merkezde kalır.

**Etkisi:** Epik ölçek, kapanış, kanca.

**Prompt (kamera bloğu):**

```text
Rapid continuous zoom out from {subject} up through the clouds to a view of the whole planet, the starting point kept exactly in the centre.
```

**Dikkat:** Başlangıç noktası kenara kayabilir. "stays centred" yazın.

Etiketler: `kapanış` `geçiş` `epik`

---

## Time-lapse — *Time-lapse*

`id: time-lapse`

**Ne yapar:** Kamera sabit, zaman hızlanır; bulutlar koşar, ışık değişir.

**Etkisi:** Zamanın geçişi.

**Prompt (kamera bloğu):**

```text
Locked camera time-lapse of {subject} from [morning] to [night], clouds racing, light shifting, people streaking. The view never changes.
```

**Dikkat:** Kamera oynayabilir ya da titreşim olabilir. "same view, camera does not move" yazın.

Etiketler: `zaman` `b-roll` `şehir`

---

## İçinden geçiş — *Pass-through*

`id: pass-through`

**Ne yapar:** Kamera bir pencere, anahtar deliği ya da duvarın içinden geçip ötesine süzülür.

**Etkisi:** Sürreal ve akıcı mekan değişimi.

**Prompt (kamera bloğu):**

```text
Camera glides straight through [window/keyhole/wall] and continues into the space beyond, arriving at {subject}.
```

**Dikkat:** Camda durabilir. "passes right through" yazın.

Etiketler: `geçiş` `sürreal`

---

## Hyperlapse — *Hyperlapse*

`id: hyperlapse`

**Ne yapar:** Kameranın da düzenli adımlarla ilerlediği time-lapse.

**Etkisi:** Şehir ritmi, yolculuk.

**Prompt (kamera bloğu):**

```text
Hyperlapse: the camera glides steadily toward {subject} while people and traffic around it move at sped-up time.
```

**Dikkat:** Kamera zıplayabilir. "smooth glide, only the surroundings are sped up" yazın.

Etiketler: `zaman` `şehir` `geçiş`

---

## Bolt cam — *Bolt cam*

`id: bolt-cam` · **Süre:** < 0.5 sn

**Ne yapar:** Özneye doğru çok hızlı ileri hareket ve ölü duruş.

**Etkisi:** Spor, fitness, vuruş anı.

**Prompt (kamera bloğu):**

```text
Ultra-fast camera strike toward {subject} in under half a second, stopping dead and sharp at the moment of impact.
```

**Dikkat:** Yavaş ya da bulanık olabilir. "very fast, sharp dead stop" yazın.

Etiketler: `spor` `enerji` `kanca`

---

## Düşüş — *Falling*

`id: falling` · **Süre:** 2–3 sn

**Ne yapar:** Kamera dümdüz aşağı, hızlanarak düşer; zemin büyür.

**Etkisi:** Panik, baş dönmesi.

**Prompt (kamera bloğu):**

```text
The camera itself falls straight down from [height] toward {subject} below, accelerating over 2 to 3 seconds, the ground rushing up.
```

**Dikkat:** Sadece tilt yapabilir. "the camera falls, not tilts" yazın.

Etiketler: `panik` `pov` `gerilim`

---

## 360° görünüm — *Omnidirectional*

`id: omnidirectional`

**Ne yapar:** Bir mekanın ortasından 360 derece görünüm; VR ya da sürükleyici içerik için.

**Etkisi:** Mekanı her yönüyle göstermek.

**Prompt (kamera bloğu):**

```text
360-degree omnidirectional view from the centre of {subject}, the full surroundings visible.
```

**Dikkat:** Kenarlar esneyip bükülebilir. Sahneyi sade ve az kişili tutun.

Etiketler: `mekan` `vr`

---

## Uçan kamera geçişi — *Flying cam transition*

`id: flying-transition` · **Süre:** 2–3 sn

**Ne yapar:** Kesme yerine bir pencere ya da kapıdan geçerek bir yerden diğerine kesintisiz uçuş.

**Etkisi:** İki mekanı tek planda bağlamak.

**Prompt (kamera bloğu):**

```text
One unbroken flight out of [place A] through [window/door] into [place B], ending on {subject}, over 2 to 3 seconds.
```

**Dikkat:** İki mekan birbirine karışabilir. Her mekanı ayrı ayrı tarif edin.

Etiketler: `geçiş` `mekan`

---

## Nesnenin içine geçiş — *Through object in*

`id: through-object-in` · **Süre:** ~2 sn

**Ne yapar:** Kamera bir nesnenin (telefon, bardak) içine girer ve yeni bir dünyada çıkar.

**Etkisi:** Ürünün içindeki dünyayı göstermek.

**Prompt (kamera bloğu):**

```text
Camera dives into {subject} and emerges inside [a new world], in one move of about 2 seconds.
```

**Dikkat:** Nesnenin yüzeyinde durabilir. "passes right into" yazın.

Etiketler: `geçiş` `sürreal` `ürün`

---

## Nesneden dışarı geçiş — *Through object out*

`id: through-object-out` · **Süre:** 2–3 sn

**Ne yapar:** Kamera bir nesnenin içinden geriye, daha büyük bir alana çıkar.

**Etkisi:** Ölçek açılımı, kapanış.

**Prompt (kamera bloğu):**

```text
Camera pulls back from [inner place] out through {subject} into [a bigger space], one smooth continuous move over 2 to 3 seconds.
```

**Dikkat:** Kesme yapabilir. "one smooth pull back, no cut" yazın.

Etiketler: `geçiş` `kapanış`

---
