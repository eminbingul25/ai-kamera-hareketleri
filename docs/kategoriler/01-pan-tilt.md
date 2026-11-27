# 1. Pan ve Tilt (Pan and tilt)

Kamera yerinden kıpırdamaz; yalnızca kendi ekseni etrafında döner, eğilir ya da yuvarlanır.

Bu kategoride **10** hareket var.

[← Tüm hareketler](../HAREKETLER.md)

## Sabit çekim — *Static shot*

`id: static-shot`

**Ne yapar:** Kamera baştan sona aynı yerde, aynı açıda ve aynı kadrajda durur.

**Etkisi:** Tüm dikkat oyuncuya ya da ürüne gider; konuşma ve sakin anlatım için ideal.

**Prompt (kamera bloğu):**

```text
Locked-off camera on a tripod, framing {subject}. The camera does not move at all for the entire shot: no pan, no tilt, no zoom, no drift. The frame at the end is identical to the frame at the start.
```

**Dikkat:** Modeller hafif kayma ya da titreme ekler. "zero camera movement, perfectly still frame" ifadesini ekleyin.

Etiketler: `diyalog` `ugc` `ürün` `gerilim`

---

## Sağa pan — *Pan right*

`id: pan-right`

**Ne yapar:** Kamera yerinde durup yatay olarak soldan sağa döner.

**Etkisi:** Mekanı yavaşça açar ya da bir bakışın yönünü takip eder.

**Prompt (kamera bloğu):**

```text
The camera stays fixed in one position and rotates smoothly to the right, horizon level, starting on [start point] and settling on {subject}. Slow, even rotation that eases to a stop.
```

**Dikkat:** Model kamerayı yana kaydırabilir (truck). "rotates in place, does not slide sideways" deyin; başlangıç ve bitiş noktasını yazın.

Etiketler: `mekan` `açılış` `b-roll`

---

## Sola pan — *Pan left*

`id: pan-left`

**Ne yapar:** Sağa pan'ın aynası: kamera yerinde sağdan sola döner.

**Etkisi:** Bir karakterden diğerine geçmek ya da yeni bir alanı göstermek için.

**Prompt (kamera bloğu):**

```text
Camera anchored in one spot, rotating smoothly to the left with a level horizon, from [start point] to {subject}. Gentle ease-in and ease-out.
```

**Dikkat:** Yön belirtmezseniz model rastgele seçer. Yönü ve "rotates in place" ifadesini yazın.

Etiketler: `mekan` `açılış` `b-roll`

---

## Sağa hızlı pan (whip) — *Whip pan right*

`id: whip-pan-right` · **Süre:** < 1 sn

**Ne yapar:** Kamera çok hızlı biçimde sağa savrulur; arası bulanıktır, sonunda yeni hedefte keskin durur.

**Etkisi:** Enerjik geçiş, sürpriz, komik zamanlama.

**Prompt (kamera bloğu):**

```text
A sudden whip pan to the right in under one second, heavy horizontal motion blur during the swing, snapping to a crisp, sharp stop on {subject}.
```

**Dikkat:** Hareket yavaş kalırsa etki kaybolur. Süre verin, "heavy motion blur" ve "hard stop" yazın.

Etiketler: `geçiş` `enerji` `komedi`

---

## Sola hızlı pan (whip) — *Whip pan left*

`id: whip-pan-left` · **Süre:** < 1 sn

**Ne yapar:** Sola doğru ani savrulma, bulanık geçiş ve net duruş.

**Etkisi:** Tepki çekimleri, spor, iki sahneyi kesmeden bağlama.

**Prompt (kamera bloğu):**

```text
Fast whip pan to the left, completed in under one second, streaking motion blur in the middle, landing sharp and still on {subject}.
```

**Dikkat:** Kurguda iki whip pan'ı birleştirecekseniz yönlerin aynı olması gerekir; yönü mutlaka yazın.

Etiketler: `geçiş` `enerji` `spor`

---

## Yukarı tilt — *Tilt up*

`id: tilt-up`

**Ne yapar:** Kamera yerinde durur, yalnızca burnunu yukarı kaldırır.

**Etkisi:** Boy, yükseklik ve güç hissi; ayaktan yüze tanıtım.

**Prompt (kamera bloğu):**

```text
Camera fixed in place, tilting upward slowly from [bottom detail] to {subject}. Only the angle changes; the camera's position and height stay the same.
```

**Dikkat:** Model kamerayı yükseltebilir (pedestal). "only tilts, does not rise" deyin.

Etiketler: `güç` `moda` `açılış`

---

## Aşağı tilt — *Tilt down*

`id: tilt-down`

**Ne yapar:** Kamera yerinde durur, açısını yukarıdan aşağıya indirir.

**Etkisi:** Yüzden ele/ürüne inmek, yüksekten aşağıya bakarak ölçek göstermek.

**Prompt (kamera bloğu):**

```text
Stationary camera tilting smoothly downward from [top detail] to {subject}, ending framed on {subject}. No vertical movement of the camera body.
```

**Dikkat:** Pedestal down ile karışır. Kameranın yerinde kaldığını vurgulayın.

Etiketler: `ürün` `mekan` `açılış`

---

## Hızlı tilt (whip) — *Whip tilt*

`id: whip-tilt` · **Süre:** < 1 sn

**Ne yapar:** Dikey eksende ani savrulma: hızlı yukarı ya da aşağı, dikey bulanıklık, sert duruş.

**Etkisi:** Yukarıdan ya da aşağıdan gelen bir şokla tepki.

**Prompt (kamera bloğu):**

```text
A sudden vertical whip tilt [up/down] in under one second, vertical motion blur streaks, stopping hard and sharp on {subject}.
```

**Dikkat:** Bulanıklık yatay çıkabilir. "vertical blur" yazın.

Etiketler: `geçiş` `enerji` `komedi`

---

## Dutch eğilme — *Dutch roll*

`id: dutch-roll`

**Ne yapar:** Kadraj düz başlar ve kamera yerinde dururken yavaşça bir yana yatar.

**Etkisi:** Tedirginlik, dengesizlik, işlerin ters gittiği hissi.

**Prompt (kamera bloğu):**

```text
Frame starts perfectly level on {subject}, then slowly rolls to one side, settling at a slight diagonal of roughly 15 degrees and holding there.
```

**Dikkat:** Model ya baştan eğik başlar ya da dönmeye devam eder. "starts level" ve "stops at a slight angle" yazın.

Etiketler: `gerilim` `korku` `dram`

---

## Kamera yuvarlanması (360° roll) — *Camera roll*

`id: camera-roll`

**Ne yapar:** Tüm görüntü kendi merkezinde tam bir tur döner; zemin tavana dönüşür.

**Etkisi:** Rüya, baş dönmesi, sarhoşluk, kaos.

**Prompt (kamera bloğu):**

```text
The entire image rotates one full 360-degree turn around the lens axis at a steady pace, {subject} staying centred, finishing level again.
```

**Dikkat:** Model özne etrafında dönebilir (orbit). "the picture itself rotates around the lens axis" deyin.

Etiketler: `sürreal` `müzik-klibi`

---
