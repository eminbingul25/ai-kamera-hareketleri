# 3. Dolly ve Takip (Dolly and track)

Kamera fiziksel olarak ileri, geri ya da özneyle birlikte hareket eder; arka plan ve ön plan birbirine göre kayar.

Bu kategoride **18** hareket var.

[← Tüm hareketler](../HAREKETLER.md)

## Dolly in — *Dolly in*

`id: dolly-in`

**Ne yapar:** Kamera aynı yükseklikte, düz bir çizgide özneye doğru fiziksel olarak ilerler.

**Etkisi:** Yakınlık, yüzleşme, kahraman tanıtımı. Ön plandaki nesneler yanlardan akar.

**Prompt (kamera bloğu):**

```text
The camera physically travels forward on a dolly toward {subject} at a steady height, foreground elements sliding past the edges, ending in a close shot. Not a zoom.
```

**Dikkat:** En sık hata: model zoom ile taklit eder. "physically moves forward, not a zoom" yazın.

Etiketler: `duygu` `gerilim` `açılış`

---

## Dolly out — *Dolly out*

`id: dolly-out`

**Ne yapar:** Kamera düz bir çizgide özneden fiziksel olarak uzaklaşır; kenarlardan yeni mekan girer.

**Etkisi:** Bağlam, yalnızlık, kapanış.

**Prompt (kamera bloğu):**

```text
The camera physically travels backward away from {subject}, new parts of [the space] entering from the frame edges as it retreats. Real movement, not a zoom.
```

**Dikkat:** Zoom out ile yapılırsa görüntü düzleşir. Gerçek geri hareket isteyin.

Etiketler: `kapanış` `duygu` `mekan`

---

## Takip çekimi — *Tracking shot*

`id: tracking-shot`

**Ne yapar:** Kamera özneyle aynı hızda hareket eder; arka plan akar.

**Etkisi:** Enerji, akış, mekan içinde yolculuk.

**Prompt (kamera bloğu):**

```text
The camera moves alongside {subject} at their exact walking pace through [location], keeping them in frame while the background streams past.
```

**Dikkat:** Model sadece pan yapabilir. Kameranın özneyle birlikte yer değiştirdiğini yazın.

Etiketler: `enerji` `yürüyüş` `b-roll`

---

## Arkadan takip (omuz üstü) — *Follow shot (over the shoulder)*

`id: follow-shot`

**Ne yapar:** Kamera öznenin arkasında, omuz hizasında kalır ve önündeki yolu gösterir.

**Etkisi:** Merak ve gerilim: izleyici, karakterin gördüğünü onunla birlikte keşfeder.

**Prompt (kamera bloğu):**

```text
Camera follows directly behind {subject} at shoulder height, keeping a constant distance, back of the head in frame and the path ahead visible.
```

**Dikkat:** Kamera yana dönüp yüzü gösterebilir. "stays behind, face never shown" yazın.

Etiketler: `gerilim` `gizem` `pov`

---

## Geri takip (yürürken konuşma) — *Reverse tracking (walk-and-talk)*

`id: reverse-tracking`

**Ne yapar:** Kamera, yüzü kameraya dönük yürüyen öznenin önünde geri geri gider.

**Etkisi:** Yürürken konuşma, kurumsal anlatım, vlog.

**Prompt (kamera bloğu):**

```text
Camera moves backward in front of {subject} as they walk toward it and talk, matching their pace so the framing stays constant, legs visibly walking.
```

**Dikkat:** Bacaklar donabilir ya da karakterler sırtını dönebilir. Yürüyen ayakları ve kameraya dönük yüzleri yazın.

Etiketler: `diyalog` `ugc` `kurumsal`

---

## Yandan takip — *Side tracking*

`id: side-tracking`

**Ne yapar:** Kamera öznenin yanında, profilden paralel ilerler.

**Etkisi:** Hız ve ritim; koşu, bisiklet, spor.

**Prompt (kamera bloğu):**

```text
Side-on view: the camera travels parallel to {subject} at their speed, the background sliding quickly behind them.
```

**Dikkat:** Kamera dönerse arka plan durgun kalır. "camera travels sideways with them" yazın.

Etiketler: `spor` `enerji` `b-roll`

---

## Alçak takip — *Low tracking*

`id: low-tracking`

**Ne yapar:** Kamera yere çok yakın, ayakların ya da tekerleklerin yanında ilerler.

**Etkisi:** Hız, ayakkabı/lastik detayı, yerden bakış.

**Prompt (kamera bloğu):**

```text
Camera skims just above the ground beside {subject}'s feet, moving at a steady speed, the ground texture rushing underneath.
```

**Dikkat:** Kamera yükselebilir. "inches above the ground, feet always in frame" yazın.

Etiketler: `ürün` `spor` `detay`

---

## Araç takibi — *Vehicle tracking*

`id: vehicle-tracking`

**Ne yapar:** Kamera bir araçla (araba, motosiklet, scooter) aynı hızda yol boyunca ilerler.

**Etkisi:** Yolculuk, özgürlük, yaşam tarzı.

**Prompt (kamera bloğu):**

```text
Camera travels beside {subject} at a matched, constant speed, the vehicle holding steady in frame while the road and scenery stream past.
```

**Dikkat:** Araç şekil değiştirebilir. Aracı ayrıntılı tarif edin ve hızın sabit olduğunu yazın.

Etiketler: `otomotiv` `yolculuk`

---

## Kovalama çekimi — *Chase shot*

`id: chase-shot`

**Ne yapar:** Aksiyona yakın, hızlı ve tepkisel bir takip.

**Etkisi:** Kaçış, panik, yüksek tempo.

**Prompt (kamera bloğu):**

```text
Fast, close, slightly frantic camera chasing right behind {subject} as they run through [location], always keeping them in frame.
```

**Dikkat:** Uzuvlar ve yüzler bulanıklaşabilir. Tek kişi, tek yön ve kısa süre tutun.

Etiketler: `gerilim` `aksiyon`

---

## Push in (yavaş yaklaşma) — *Push in*

`id: push-in`

**Ne yapar:** Çok yavaş ve kısa bir ileri hareket; örneğin belden göğüse.

**Etkisi:** Karakterin aklına bir şeyin düştüğü an; duygusal yoğunlaşma.

**Prompt (kamera bloğu):**

```text
A very slow, subtle push in toward {subject}, moving from a medium shot to a medium close-up over the whole shot. Physical move, not a zoom.
```

**Dikkat:** Hızlı olursa dolly in'e dönüşür. "very slow, small move" yazın.

Etiketler: `duygu` `dram`

---

## Pull out (yavaş uzaklaşma) — *Pull out*

`id: pull-out`

**Ne yapar:** Yavaş geri hareket; kişinin çevresinde boşluk açılır.

**Etkisi:** Yalnızlık, büyük bir olaydan sonraki sessizlik.

**Prompt (kamera bloğu):**

```text
Slow physical pull back from {subject}, empty space opening up around them, objects passing the frame edges. Not a zoom.
```

**Dikkat:** Zoom out gibi düz görünebilir. Kenarlardan geçen nesneler isteyin.

Etiketler: `duygu` `kapanış`

---

## Süper dolly in — *Super dolly in*

`id: super-dolly-in` · **Süre:** ~2 sn

**Ne yapar:** Bir mekan boyunca uzun ve hızlı bir ileri hareket; yakın planda biter.

**Etkisi:** Karakter tanıtımı, kanca, acil durum.

**Prompt (kamera bloğu):**

```text
A long, fast forward rush through [the space], covering a great distance in about 2 seconds, ending on a close-up of {subject}.
```

**Dikkat:** Kısa bir hareket ya da zoom olabilir. Mesafeyi ve hızı vurgulayın.

Etiketler: `kanca` `enerji` `açılış`

---

## Süper dolly out — *Super dolly out*

`id: super-dolly-out` · **Süre:** ~2 sn

**Ne yapar:** Yakın plandan çok geniş bir görüntüye uzun ve hızlı geri hareket.

**Etkisi:** Kişiyi küçük gösterir; ölçek ve yalnızlık.

**Prompt (kamera bloğu):**

```text
Starting on a close-up of {subject}, the camera races backward a long distance in about 2 seconds, ending on a huge wide view of [the space].
```

**Dikkat:** Zoom ile yapılırsa derinlik kaybolur. Gerçek geri hareket isteyin.

Etiketler: `kapanış` `mekan` `duygu`

---

## Çift dolly (süzülme) — *Double dolly*

`id: double-dolly`

**Ne yapar:** Özne de kamerayla aynı hızda kayar; ayakları kıpırdamaz, arka plan akar.

**Etkisi:** Rüya gibi, dalgın, dünyadan kopuk hissi.

**Prompt (kamera bloğu):**

```text
{subject} glides forward together with the camera, standing upright with feet not moving, as if on a hidden platform, while [the street] slides past behind them.
```

**Dikkat:** Model normal yürüyüş çizer. "feet still, gliding" yazın.

Etiketler: `sürreal` `müzik-klibi` `duygu`

---

## Kahraman çekimi — *Hero cam*

`id: hero-cam`

**Ne yapar:** Alçak açıdan, hafif yandan, kameraya doğru yürüyen özneyle birlikte geri giden kamera.

**Etkisi:** Büyük giriş, güç, özgüven.

**Prompt (kamera bloğu):**

```text
Low-angle camera, slightly off to one side, retreating as {subject} walks confidently toward it, strong backlight behind them.
```

**Dikkat:** Hareketsiz bir alçak açı portresi çıkabilir. Yürüyüşü ve kameranın geri gittiğini yazın.

Etiketler: `güç` `açılış` `yürüyüş`

---

## Konveyör kayması — *Conveyor*

`id: conveyor`

**Ne yapar:** Tekrarlanan nesnelerden oluşan bir sıra boyunca sabit hızda yana kayış.

**Etkisi:** Ritim, üretim, düzen; döngü videoları.

**Prompt (kamera bloğu):**

```text
Smooth sideways glide along a row of {subject} at one perfectly constant speed, items passing through frame in an even rhythm.
```

**Dikkat:** Hız değişebilir. "perfectly constant speed" yazın.

Etiketler: `b-roll` `ürün` `döngü`

---

## Göze dalış — *Eyes in*

`id: eyes-in`

**Ne yapar:** Yüzden başlayıp tek bir gözün içine, göz ekranı doldurana kadar yaklaşma.

**Etkisi:** Anı, flashback, zihnin içine geçiş.

**Prompt (kamera bloğu):**

```text
Slow continuous move from {subject}'s face into one eye until the iris fills the entire frame, the face staying identical throughout.
```

**Dikkat:** Model güzel bir yakın planda durabilir. Bitiş karesinin "iris fills the frame" olduğunu yazın.

Etiketler: `duygu` `gizem` `geçiş`

---

## Ağza dalış — *Mouth in*

`id: mouth-in`

**Ne yapar:** Dudaklar kadrajı doldurana kadar yavaş yaklaşma.

**Etkisi:** İştah, fısıltı, tehdit; duyusal yakınlık.

**Prompt (kamera bloğu):**

```text
Slow move toward {subject}'s lips until they fill the frame as [action, e.g. they take a bite].
```

**Dikkat:** Ağız açık bir portrede durabilir. Dudakların kadrajı doldurduğunu yazın.

Etiketler: `detay` `yemek` `kanca`

---
