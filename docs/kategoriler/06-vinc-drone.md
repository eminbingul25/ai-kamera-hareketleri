# 6. Vinç, Drone ve Havadan (Crane, drone and aerial)

Kamera yükselir, alçalır ya da havadan uçar; ölçek, mekan ve büyüklük duygusu kurar.

Bu kategoride **12** hareket var.

[← Tüm hareketler](../HAREKETLER.md)

## Vinç yukarı — *Crane up*

`id: crane-up`

**Ne yapar:** Kamera özneden yükselerek uzaklaşır.

**Etkisi:** Mekan, ölçek, kapanış.

**Prompt (kamera bloğu):**

```text
Crane shot rising up and away from {subject} into the air, revealing [the whole place] spread out below.
```

**Dikkat:** Aşağıda yeni beliren alanlar uydurma görünebilir. Neyin görüneceğini tarif edin.

Etiketler: `kapanış` `mekan` `geçiş`

---

## Vinç aşağı — *Crane down*

`id: crane-down`

**Ne yapar:** Kamera yüksekten özne seviyesine iner.

**Etkisi:** Karakter tanıtımı, etkinlik açılışı.

**Prompt (kamera bloğu):**

```text
Crane descends from high above [the place] down to eye level, landing on {subject}.
```

**Dikkat:** Yanlış kişide inebilir. İnişin kimde biteceğini yazın.

Etiketler: `açılış` `etkinlik` `mekan`

---

## Drone yaklaşma — *Drone push in*

`id: drone-push-in`

**Ne yapar:** Drone uzaktan bir özneye doğru uçar.

**Etkisi:** Varış, keşif, mekan kurulumu.

**Prompt (kamera bloğu):**

```text
Aerial drone flies in from far away over [landscape] toward {subject}, ending close on them.
```

**Dikkat:** Özne kaybolabilir ya da çok küçük kalabilir. Bitişin yakın olduğunu yazın.

Etiketler: `mekan` `yolculuk` `açılış`

---

## Drone geri çekilme — *Drone pull back*

`id: drone-pull-back`

**Ne yapar:** Drone geriye ve yukarı uçarak manzarayı açığa çıkarır.

**Etkisi:** Özgürlük, ölçek, duygusal kapanış.

**Prompt (kamera bloğu):**

```text
Drone pulls back and rises away from {subject}, revealing [two or three specific landscape features].
```

**Dikkat:** Manzara tekrar eden ya da sahte görünebilir. Somut coğrafi öğeler adlandırın.

Etiketler: `kapanış` `doğa` `duygu`

---

## Helikopter çekimi — *Helicopter shot*

`id: helicopter`

**Ne yapar:** Bir şehir ya da manzara üzerinde yüksek, geniş ve sabit uçuş.

**Etkisi:** Mekan kurulumu, gayrimenkul, seyahat.

**Prompt (kamera bloğu):**

```text
High, wide, steady helicopter flight over {subject} at [time of day], slow and stable.
```

**Dikkat:** Binalar eriyebilir. Yavaş uçuş ve silüet tarifi ekleyin.

Etiketler: `mekan` `şehir` `b-roll`

---

## Jib çekimi — *Jib shot*

`id: jib-shot` · **Süre:** 2–3 sn

**Ne yapar:** İnsan boyunda kısa ve yumuşak yükselme ya da süpürme; yaklaşık 2-3 saniye.

**Etkisi:** İç mekanlarda zarif hareket.

**Prompt (kamera bloğu):**

```text
Short, gentle jib move of about one metre, rising from [start] to {subject} over 2 to 3 seconds.
```

**Dikkat:** Hareket fazla büyük olabilir. "small move, about a metre" yazın.

Etiketler: `b-roll` `yaşam-tarzı`

---

## Jib yukarı — *Jib up*

`id: jib-up`

**Ne yapar:** Bir yüzden yükselerek grubu gösteren kısa hareket.

**Etkisi:** Bireyden topluluğa geçiş.

**Prompt (kamera bloğu):**

```text
Short jib rise from a close view of one face up to reveal {subject} gathered around.
```

**Dikkat:** Yeni beliren kişiler tuhaf görünebilir. Grubu önceden tarif edin.

Etiketler: `açılış` `etkinlik`

---

## Jib aşağı — *Jib down*

`id: jib-down`

**Ne yapar:** Yukarıdan özneye kısa bir iniş; göz hizasında biter.

**Etkisi:** Varış, ürün sunumu.

**Prompt (kamera bloğu):**

```text
Short gentle jib drop from above, ending at eye level on {subject}.
```

**Dikkat:** Yanlış yerde durabilir. Duruş noktasını tam yazın.

Etiketler: `ürün` `yaşam-tarzı`

---

## Vinç üstten geçiş — *Crane over*

`id: crane-over` · **Süre:** 4–5 sn

**Ne yapar:** Sahnenin üzerinden yükselip geçerken aşağı eğilir; tam tepeden bakışla biter.

**Etkisi:** Sahneyi harita gibi gösterir.

**Prompt (kamera bloğu):**

```text
Camera rises and travels over {subject} while tilting down, ending looking straight down in a top-down view, over 4 to 5 seconds.
```

**Dikkat:** Yarıda durabilir. "ending looking straight down" yazın.

Etiketler: `mekan` `kapanış` `etkinlik`

---

## Baş üstünden vinç — *Crane over the head*

`id: crane-over-head` · **Süre:** 4–5 sn

**Ne yapar:** Göz hizasından başlar, kişinin başının üstünden geçer, neredeyse tepeden bakışla biter.

**Etkisi:** Yalnızlık, tefekkür, dramatik kapanış.

**Prompt (kamera bloğu):**

```text
Starting at eye level on {subject}, the camera lifts up and over their head, ending looking almost straight down at them, over 4 to 5 seconds.
```

**Dikkat:** Kişi yassı görünebilir. Hareketi yavaş, bedeni doğal tutun.

Etiketler: `duygu` `kapanış` `dram`

---

## Havadan takip — *Aerial*

`id: aerial`

**Ne yapar:** Kara, yol ya da su üzerinde bir özneyi yüksekten sabitçe izleyen görüntü.

**Etkisi:** Epik, yolculuk, seyahat.

**Prompt (kamera bloğu):**

```text
High aerial view steadily following {subject} along [road/coast/river], {subject} small in frame.
```

**Dikkat:** Özne şekil değiştirebilir. Özneyi küçük, hareketi yavaş tutun.

Etiketler: `mekan` `otomotiv` `yolculuk`

---

## FPV drone — *FPV drone*

`id: fpv-drone`

**Ne yapar:** Hızlı, yakın, yarış tarzı uçuş; boşluklardan geçer, sonda yavaşlar.

**Etkisi:** Adrenalin, mekan turu, kanca.

**Prompt (kamera bloğu):**

```text
Fast FPV racing drone dives and weaves through [location], skimming past [obstacles], then slows and settles on {subject}.
```

**Dikkat:** Duvarlara çarpabilir, nesneler dönüşebilir. Açık bir rota ve bitiş noktası yazın.

Etiketler: `enerji` `kanca` `mekan`

---
