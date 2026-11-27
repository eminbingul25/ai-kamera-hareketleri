# 4. Fiziksel Hareketler (Physical moves)

Yana kayma (truck/slider), dikey yükselme (pedestal), yay ve tam tur (arc/orbit) gibi kameranın uzayda yer değiştirdiği hareketler.

Bu kategoride **16** hareket var.

[← Tüm hareketler](../HAREKETLER.md)

## Sağa truck — *Truck right*

`id: truck-right`

**Ne yapar:** Kamera aynı yöne bakarak düz bir çizgide sağa kayar.

**Etkisi:** Sıralı nesneleri teker teker göstermek.

**Prompt (kamera bloğu):**

```text
Camera slides straight sideways to the right, lens facing the same direction the whole time, passing along {subject}.
```

**Dikkat:** Pan ile karışır. "slides sideways, does not rotate" yazın.

Etiketler: `b-roll` `ürün` `moda`

---

## Sola truck — *Truck left*

`id: truck-left`

**Ne yapar:** Kamera aynı yöne bakarak sola kayar.

**Etkisi:** Bir sırayı, kalabalığı ya da mekanı yan yan taramak.

**Prompt (kamera bloğu):**

```text
Camera trucks left in a straight line, facing forward without rotating, gliding past {subject}.
```

**Dikkat:** Kamera dönebilir. "no rotation" yazın, neyin önünden geçildiğini belirtin.

Etiketler: `b-roll` `mekan`

---

## Pedestal up (dikey yükselme) — *Pedestal up*

`id: pedestal-up`

**Ne yapar:** Kameranın tamamı açı değişmeden dümdüz yukarı çıkar.

**Etkisi:** Aşağıdan yukarıya tanıtım, kahraman girişi.

**Prompt (kamera bloğu):**

```text
The whole camera rises vertically, staying perfectly level without tilting, from [lower point] up to {subject}.
```

**Dikkat:** Tilt up ile karışır. "camera body lifts, angle stays level" yazın.

Etiketler: `açılış` `güç` `spor`

---

## Pedestal down (dikey alçalma) — *Pedestal down*

`id: pedestal-down`

**Ne yapar:** Kameranın tamamı açı değişmeden dümdüz aşağı iner.

**Etkisi:** Yüzden ellere/işe inmek, ölçek göstermek.

**Prompt (kamera bloğu):**

```text
The camera lowers straight down, staying level, from [upper point] to {subject}.
```

**Dikkat:** Tilt down ile karışır. Başlangıç ve bitiş noktalarını yazın.

Etiketler: `mekan` `ürün`

---

## Sağa slider — *Slider right*

`id: slider-right`

**Ne yapar:** Kısa ve yavaş bir sağa kayış; ön plan arka plandan hızlı akar (parallax).

**Etkisi:** Düz bir ürün ya da röportaj kadrajına hafif canlılık ve premium his.

**Prompt (kamera bloğu):**

```text
Slow, short slider move to the right, only a few centimetres, with [a foreground object] close to the lens and {subject} behind it, creating gentle parallax.
```

**Dikkat:** Fazla uzun ya da hızlı olursa etki bozulur. Ön planda bir nesne tanımlayın.

Etiketler: `ürün` `röportaj` `ugc`

---

## Sola slider — *Slider left*

`id: slider-left`

**Ne yapar:** Kısa ve yavaş bir sola kayış, ön plan-arka plan derinliğiyle.

**Etkisi:** Sakin, şık ürün ve yaşam tarzı görüntüsü.

**Prompt (kamera bloğu):**

```text
Gentle short slide to the left, camera not rotating, [near object] passing in the foreground with {subject} in the background.
```

**Dikkat:** Hızlı pan'a dönüşebilir. "small, slow slide" yazın.

Etiketler: `ürün` `b-roll`

---

## Ön plandan geçiş — *Push past*

`id: push-past`

**Ne yapar:** Kamera yakındaki bir nesnenin (kapı, kenar, açıklık) yanından ilerleyip ötesindeki alana girer.

**Etkisi:** Gizlice içeri bakmak; doğal bir giriş.

**Prompt (kamera bloğu):**

```text
Camera pushes forward past [a close foreground object] which slides out of view at the frame edge, revealing {subject} in the space beyond.
```

**Dikkat:** Ön plan nesnesi eriyebilir. Nesneyi tarif edin ve "slides out at the edge" yazın.

Etiketler: `açılış` `giriş` `ugc`

---

## Sağa yay — *Arc right*

`id: arc-right`

**Ne yapar:** Özne etrafında aynı mesafede sağa doğru sığ bir yay.

**Etkisi:** Kesmeden öznenin yeni bir yüzünü göstermek.

**Prompt (kamera bloğu):**

```text
Camera arcs a short distance to the right around {subject}, keeping the same distance and height, revealing a new side of them.
```

**Dikkat:** Fazla yaklaşabilir ya da tam tura dönebilir. "short arc, same distance" yazın.

Etiketler: `dram` `röportaj`

---

## Sola yay — *Arc left*

`id: arc-left`

**Ne yapar:** Özne etrafında aynı mesafede sola doğru sığ bir yay.

**Etkisi:** Ürünün etiketini göstermek, sahneye hareket katmak.

**Prompt (kamera bloğu):**

```text
Short arc to the left around {subject} at a constant distance; {subject} itself remains completely unchanged, only the camera moves.
```

**Dikkat:** Ürün şekil değiştirebilir. "subject unchanged" yazın.

Etiketler: `ürün` `enerji`

---

## Saat yönünde orbit — *Orbit clockwise*

`id: orbit-clockwise`

**Ne yapar:** Özne merkezde kalırken saat yönünde tam tur.

**Etkisi:** Kahraman tanıtımı, romantizm, ürün lansmanı.

**Prompt (kamera bloğu):**

```text
Slow, smooth clockwise orbit around {subject} at a constant distance, {subject} centred throughout, against a simple background.
```

**Dikkat:** Özne bozulabilir ya da arka plan zıplayabilir. Yavaş hız ve sade arka plan isteyin.

Etiketler: `ürün` `moda` `döngü`

---

## Saat yönünün tersine orbit — *Orbit counterclockwise*

`id: orbit-counterclockwise`

**Ne yapar:** Saat yönünün tersine tam tur.

**Etkisi:** Premium ürün, otomobil ve sunucu çekimleri.

**Prompt (kamera bloğu):**

```text
Slow counterclockwise orbit around {subject}, same distance, same face and clothing from every angle.
```

**Dikkat:** Yüz dönüş sırasında değişebilir. Kimliğin sabit kaldığını yazın.

Etiketler: `ürün` `otomotiv`

---

## Döner tabla — *Lazy Susan*

`id: lazy-susan`

**Ne yapar:** Kamera sabit; nesne bir döner tablada kendi etrafında döner.

**Etkisi:** Ürünün her yüzünü temiz biçimde gösterir.

**Prompt (kamera bloğu):**

```text
Static eye-level camera; {subject} rotates slowly on a turntable, showing every side. Only the object turns.
```

**Dikkat:** Kamera dönebilir. "camera does not move, only the object rotates" yazın.

Etiketler: `ürün` `döngü`

---

## 3D tur — *3D rotation*

`id: 3d-rotation`

**Ne yapar:** Temiz bir stüdyoda nesnenin etrafında tek pürüzsüz tur; başladığı karede biter, döngü olur.

**Etkisi:** Premium, CGI hissi veren ürün tanıtımı.

**Prompt (kamera bloğu):**

```text
One smooth full rotation around {subject} in a clean seamless studio, ending on the exact starting view so it loops, details sharp throughout.
```

**Dikkat:** Dönüşün ortasında detaylar bulanıklaşabilir. Yavaş tutun ve "same product throughout" yazın.

Etiketler: `ürün` `döngü`

---

## Robot kol — *Robo arm*

`id: robo-arm`

**Ne yapar:** Makine hassasiyetinde eğri hareket ya da çok kısa bir patlama; seçilen karede keskin durur.

**Etkisi:** Yüksek bütçeli reklam hissi, teknoloji, lüks.

**Prompt (kamera bloğu):**

```text
Precise motion-control robotic camera move: [path] around {subject} at perfectly even speed, no shake, stopping sharply on [the final view].
```

**Dikkat:** Yumuşak ya da sallantılı olabilir. "machine-precise, sharp stop" yazın.

Etiketler: `ürün` `enerji`

---

## Kıpırtı (wiggle) — *Wiggle*

`id: wiggle`

**Ne yapar:** Aynı yöne bakarken çok küçük sağa-sola sallanma.

**Etkisi:** Durgun bir sahneyi "canlı fotoğraf" gibi yaşatır.

**Prompt (kamera bloğu):**

```text
Tiny, gentle left-right rocking of the camera, facing {subject} the whole time; the scene otherwise almost still.
```

**Dikkat:** Büyük olursa baş döndürür. "very small" yazın.

Etiketler: `döngü` `b-roll` `minimal`

---

## Parallaks — *Parallax*

`id: parallax`

**Ne yapar:** Önünde yakın bir nesne olan her yana hareket; yakın nesneler daha hızlı akar.

**Etkisi:** Derinlik ve premium his.

**Prompt (kamera bloğu):**

```text
Camera slides sideways with three depth layers: [near object] close to the lens, [middle element] in the midground and {subject} in the background, near layers moving faster.
```

**Dikkat:** Yakın bir nesne yoksa derinlik oluşmaz. Mutlaka ön plan tanımlayın.

Etiketler: `b-roll` `ürün` `mekan`

---
